import math
import re
import shutil
import struct
import subprocess
from dataclasses import dataclass
from os import X_OK, access, defpath, environ, pathsep
from pathlib import Path
from typing import Annotated, Literal

from pydantic import BaseModel, BeforeValidator, ValidationError

from publisher.config import PublisherSettings
from publisher.errors import PublisherError

AUDIO_FORMATS = {".wav": "wav", ".flac": "flac", ".mp3": "mp3", ".m4a": "mov", ".aac": "aac"}
MIN_DURATION = 10
TARGET = "I=-16:TP=-1.5:LRA=11"
MEASUREMENT = re.compile(r'\{\s*"input_i"[^{}]+\}', re.DOTALL)


def missing_rate(value: object) -> object:
    return None if value == "N/A" else value


type OptionalRate = Annotated[int | None, BeforeValidator(missing_rate)]


class ProbeStream(BaseModel):
    codec_name: str
    profile: str | None = None
    sample_rate: int
    channels: int
    bit_rate: OptionalRate = None


class ProbeFormat(BaseModel):
    format_name: str
    duration: float
    size: int
    bit_rate: OptionalRate = None


class AudioProbe(BaseModel):
    streams: list[ProbeStream]
    format: ProbeFormat


class Loudness(BaseModel):
    input_i: float
    input_tp: float
    input_lra: float
    input_thresh: float
    target_offset: float


@dataclass(frozen=True)
class AudioAnalysis:
    probe: AudioProbe
    loudness: Loudness


@dataclass(frozen=True)
class ProcessedAudio:
    path: Path
    probe: AudioProbe
    loudness: Loudness

    @property
    def duration_seconds(self) -> int:
        return math.floor(self.probe.format.duration + 0.5)


class AudioProcessor:
    def __init__(self, settings: PublisherSettings) -> None:
        self.settings = settings
        self.ffmpeg = self._binary(settings.ffmpeg_bin, "FFmpeg")
        self.ffprobe = self._binary(settings.ffprobe_bin, "FFprobe")

    @staticmethod
    def _binary(configured: str, name: str) -> Path:
        # For bare executable names, search the user's PATH without an implicit current directory.
        configured_path = Path(configured)
        candidate: str | None = None
        if configured_path.is_absolute():
            candidate = str(configured_path)
        elif configured_path.name == configured:
            candidate = _find_in_path(configured)
        if candidate is None:
            raise PublisherError(
                f"{name} est introuvable. Vérifier le PATH ou {name.upper()}_BIN.", 4
            )
        path = Path(candidate).resolve()
        if (
            not path.is_file()
            or not access(path, X_OK)
            or path.suffix.lower()
            in {
                ".bat",
                ".cmd",
                ".ps1",
            }
        ):
            raise PublisherError(f"Exécutable {name} invalide.", 4)
        return path

    def _run(self, binary: Path, arguments: list[str]) -> subprocess.CompletedProcess[str]:
        try:
            # The executable is resolved from trusted CLI settings and filenames are absolute.
            return subprocess.run(  # noqa: S603
                [str(binary), *arguments],
                stdin=subprocess.DEVNULL,
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                shell=False,
                check=True,
                timeout=self.settings.publisher_media_timeout_seconds,
            )
        except subprocess.TimeoutExpired as error:
            raise PublisherError(f"Délai de traitement dépassé pour {binary.stem}.", 4) from error
        except subprocess.CalledProcessError as error:
            details = "\n".join((error.stderr or "").strip().splitlines()[-6:])[-1600:]
            raise PublisherError(
                f"{binary.stem} a rejeté le média (code {error.returncode}). {details}", 4
            ) from error
        except OSError as error:
            raise PublisherError(f"Impossible de lancer {binary.stem}.", 4) from error

    def _version(self, binary: Path) -> str:
        lines = self._run(binary, ["-version"]).stdout.splitlines()
        if not lines or not lines[0].strip():
            raise PublisherError(f"Version de {binary.stem} introuvable.", 4)
        return lines[0]

    def versions(self) -> tuple[str, str]:
        return self._version(self.ffmpeg), self._version(self.ffprobe)

    @staticmethod
    def _input_options(path: Path) -> list[str]:
        format_name = AUDIO_FORMATS.get(path.suffix.lower())
        if format_name is None:
            raise PublisherError("Extension audio non prise en charge.")
        return [
            "-protocol_whitelist",
            "file",
            "-format_whitelist",
            format_name,
            "-err_detect",
            "explode",
            "-i",
            str(path.resolve(strict=True)),
        ]

    def probe(self, path: Path) -> AudioProbe:
        result = self._run(
            self.ffprobe,
            [
                "-v",
                "error",
                *self._input_options(path),
                "-select_streams",
                "a",
                "-show_entries",
                "format=format_name,duration,size,bit_rate:"
                "stream=codec_name,profile,sample_rate,channels,bit_rate",
                "-of",
                "json",
            ],
        )
        try:
            probe = AudioProbe.model_validate_json(result.stdout)
        except ValidationError as error:
            raise PublisherError("Métadonnées audio incomplètes ou invalides.", 4) from error
        if (
            len(probe.streams) != 1
            or probe.streams[0].channels < 1
            or probe.streams[0].sample_rate < 1
            or probe.format.size != path.stat().st_size
            or not math.isfinite(probe.format.duration)
            or probe.format.duration <= MIN_DURATION
        ):
            raise PublisherError("Un flux audio valide de plus de 10 secondes est requis.")
        expected = AUDIO_FORMATS[path.suffix.lower()]
        if expected not in probe.format.format_name.split(","):
            raise PublisherError("Le conteneur réel ne correspond pas à l’extension.")
        codecs = {".flac": "flac", ".mp3": "mp3", ".aac": "aac"}
        if (
            path.suffix.lower() in codecs
            and probe.streams[0].codec_name != codecs[path.suffix.lower()]
        ):
            raise PublisherError("Le codec réel ne correspond pas à l’extension.")
        return probe

    def _measure(self, path: Path, channels: Literal[1, 2]) -> Loudness:
        layout = "mono" if channels == 1 else "stereo"
        result = self._run(
            self.ffmpeg,
            [
                "-hide_banner",
                "-nostdin",
                "-nostats",
                "-xerror",
                *self._input_options(path),
                "-map",
                "0:a:0",
                "-vn",
                "-sn",
                "-dn",
                "-af",
                f"aformat=channel_layouts={layout},loudnorm={TARGET}:print_format=json",
                "-f",
                "null",
                "-",
            ],
        )
        match = MEASUREMENT.search(result.stderr)
        try:
            if match is None:
                raise ValueError("Mesure absente.")
            measurement = Loudness.model_validate_json(match[0])
            if not all(
                math.isfinite(value)
                for value in (
                    measurement.input_i,
                    measurement.input_tp,
                    measurement.input_lra,
                    measurement.input_thresh,
                    measurement.target_offset,
                )
            ):
                raise ValueError("Signal silencieux ou non mesurable.")
        except (ValidationError, ValueError) as error:
            raise PublisherError("Loudness non mesurable. Vérifier le signal audio.", 4) from error
        return measurement

    def inspect(self, source: Path) -> AudioAnalysis:
        probe = self.probe(source)
        channels = 1 if probe.streams[0].channels == 1 else 2
        return AudioAnalysis(probe, self._measure(source, channels))

    def process(self, source: Path, target: Path, analysis: AudioAnalysis) -> ProcessedAudio:
        if target.exists() or target.is_symlink():
            raise PublisherError("Le fichier audio de destination existe déjà.", 4)
        channels = 1 if analysis.probe.streams[0].channels == 1 else 2
        layout = "mono" if channels == 1 else "stereo"
        measured = analysis.loudness
        effect = (
            f"aformat=channel_layouts={layout},loudnorm={TARGET}:linear=true:"
            f"measured_I={measured.input_i}:measured_TP={measured.input_tp}:"
            f"measured_LRA={measured.input_lra}:measured_thresh={measured.input_thresh}:"
            f"offset={measured.target_offset}"
        )
        self._run(
            self.ffmpeg,
            [
                "-hide_banner",
                "-nostdin",
                "-nostats",
                "-xerror",
                "-n",
                *self._input_options(source),
                "-map",
                "0:a:0",
                "-vn",
                "-sn",
                "-dn",
                "-af",
                effect,
                "-map_metadata",
                "-1",
                "-map_metadata:s:a",
                "-1",
                "-map_chapters",
                "-1",
                "-c:a",
                "aac",
                "-profile:a",
                "aac_low",
                "-b:a",
                self.settings.publisher_audio_bitrate,
                "-ar",
                str(self.settings.publisher_audio_sample_rate),
                "-ac",
                str(channels),
                "-movflags",
                "+faststart",
                str(target.resolve()),
            ],
        )
        probe = self.probe(target)
        stream = probe.streams[0]
        loudness = self._measure(target, channels)
        if (
            stream.codec_name != "aac"
            or stream.profile != "LC"
            or stream.sample_rate != self.settings.publisher_audio_sample_rate
            or stream.channels != channels
            or abs(probe.format.duration - analysis.probe.format.duration) > 1
            or not has_faststart(target)
            or abs(loudness.input_i + 16) > 1
            or loudness.input_tp > -1
            or loudness.input_lra > 13
        ):
            raise PublisherError(
                "M4A non conforme après encodage "
                f"({loudness.input_i} LUFS, {loudness.input_tp} dBTP, "
                f"{loudness.input_lra} LU).",
                4,
            )
        return ProcessedAudio(target, probe, loudness)


def _find_in_path(name: str) -> str | None:
    for entry in environ.get("PATH", defpath).split(pathsep):
        directory = Path(entry.strip('"'))
        if directory.is_absolute() and (candidate := shutil.which(str(directory / name))):
            return candidate
    return None


def has_faststart(path: Path) -> bool:
    total = path.stat().st_size
    moov = False
    with path.open("rb") as stream:
        while (offset := stream.tell()) + 8 <= total:
            size, kind = struct.unpack(">I4s", stream.read(8))
            size = int(size)
            if size == 1:
                extended = stream.read(8)
                if len(extended) != 8:
                    return False
                size = int.from_bytes(extended, "big")
            elif size == 0:
                size = total - offset
            if size < stream.tell() - offset or offset + size > total:
                return False
            if kind == b"mdat":
                return moov
            moov = moov or kind == b"moov"
            stream.seek(offset + size)
    return False
