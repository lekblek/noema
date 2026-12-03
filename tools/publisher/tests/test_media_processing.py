import math
import sys
import wave
from pathlib import Path

import pytest
from PIL import Image, ImageDraw

from publisher.audio_processor import AudioProcessor, has_faststart
from publisher.config import PublisherSettings
from publisher.demo import synthesize
from publisher.errors import PublisherError
from publisher.image_processor import process_cover, validate_cover


def test_real_probe_normalization_and_faststart(
    source: Path,
    tmp_path: Path,
    settings: PublisherSettings,
) -> None:
    audio = source / "audio.wav"
    original = audio.read_bytes()
    processor = AudioProcessor(settings)
    assert processor.versions()[0].startswith("ffmpeg version")
    analysis = processor.inspect(audio)
    assert analysis.probe.streams[0].codec_name == "pcm_s16le"
    target = tmp_path / "Sortie audio accentuée.m4a"
    output = processor.process(audio, target, analysis)
    stream = output.probe.streams[0]
    assert (stream.codec_name, stream.profile, stream.sample_rate, stream.channels) == (
        "aac",
        "LC",
        44100,
        1,
    )
    assert output.duration_seconds == 12
    assert output.probe.format.size == target.stat().st_size
    assert math.isclose(output.loudness.input_i, -16, abs_tol=1)
    assert output.loudness.input_tp <= -1
    assert output.loudness.input_lra <= 13
    assert has_faststart(target)
    assert audio.read_bytes() == original
    with pytest.raises(PublisherError, match="existe déjà"):
        processor.process(audio, target, analysis)


@pytest.mark.parametrize(
    ("suffix", "codec", "expected"),
    [
        (".flac", "flac", "flac"),
        (".mp3", "libmp3lame", "mp3"),
        (".aac", "aac", "aac"),
        (".m4a", "aac", "aac"),
    ],
)
def test_accepted_audio_formats(
    tmp_path: Path,
    source: Path,
    settings: PublisherSettings,
    suffix: str,
    codec: str,
    expected: str,
) -> None:
    import subprocess

    processor = AudioProcessor(settings)
    path = tmp_path / f"source{suffix}"
    # The arguments are fixed fixture parameters and two paths from pytest's temporary directory.
    subprocess.run(  # noqa: S603
        [
            str(processor.ffmpeg),
            "-v",
            "error",
            "-nostdin",
            "-n",
            "-i",
            str(source / "audio.wav"),
            "-c:a",
            codec,
            str(path),
        ],
        check=True,
        shell=False,
        timeout=30,
    )
    assert processor.inspect(path).probe.streams[0].codec_name == expected


def test_reject_short_spoofed_and_corrupt_audio(
    tmp_path: Path,
    source: Path,
    settings: PublisherSettings,
) -> None:
    processor = AudioProcessor(settings)
    short = tmp_path / "short.wav"
    synthesize(short, 330, seconds=10)
    with pytest.raises(PublisherError, match="plus de 10 secondes"):
        processor.inspect(short)
    spoof = tmp_path / "spoof.mp3"
    spoof.write_bytes((source / "audio.wav").read_bytes())
    with pytest.raises(PublisherError):
        processor.inspect(spoof)
    corrupted = tmp_path / "corrupt.wav"
    corrupted.write_bytes(b"RIFF\x01\x00bad")
    with pytest.raises(PublisherError):
        processor.inspect(corrupted)


def test_reject_missing_executable(settings: PublisherSettings) -> None:
    absent = settings.model_copy(update={"ffmpeg_bin": "noema-missing-ffmpeg.exe"})
    with pytest.raises(PublisherError, match="FFmpeg est introuvable") as failure:
        AudioProcessor(absent)
    assert failure.value.exit_code == 4


def test_silent_audio_is_rejected(tmp_path: Path, settings: PublisherSettings) -> None:
    source = tmp_path / "silence.wav"
    with wave.open(str(source), "wb") as sound:
        sound.setnchannels(1)
        sound.setsampwidth(2)
        sound.setframerate(44100)
        sound.writeframes(b"\x00\x00" * (44100 * 12))
    with pytest.raises(PublisherError, match="Loudness non mesurable"):
        AudioProcessor(settings).inspect(source)


def test_tool_discovery_ignores_implicit_working_directory(
    settings: PublisherSettings,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    filename = "ffmpeg.exe" if sys.platform == "win32" else "ffmpeg"
    fake = tmp_path / filename
    fake.write_bytes(b"fixture non executable")
    fake.chmod(0o700)
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("PATH", str(tmp_path / "absent"))
    settings = settings.model_copy(update={"ffmpeg_bin": "ffmpeg"})
    with pytest.raises(PublisherError, match="FFmpeg est introuvable"):
        AudioProcessor(settings)


@pytest.mark.parametrize(
    ("suffix", "format"),
    [
        ("png", "PNG"),
        ("jpg", "JPEG"),
        ("webp", "WEBP"),
    ],
)
def test_cover_formats_and_metadata_removed(tmp_path: Path, suffix: str, format: str) -> None:
    original = tmp_path / f"cover.{suffix}"
    exif = Image.Exif()
    exif[274] = 6
    exif[315] = "Identité privée de test"
    exif[34853] = {1: "N", 2: (1.0, 2.0, 3.0)}
    with Image.new("RGB", (950, 650), "#2E4035") as image:
        image.save(original, format=format, exif=exif)
    source_bytes = original.read_bytes()
    assert validate_cover(original) == (650, 950)
    target = tmp_path / "out.webp"
    assert process_cover(original, target) > 0
    with Image.open(target) as cover:
        assert cover.format == "WEBP" and cover.size == (800, 800)
        assert not cover.getexif()
        assert set(cover.info).isdisjoint({"exif", "xmp", "icc_profile"})
    assert original.read_bytes() == source_bytes


def test_cover_preserves_palette_transparency(tmp_path: Path) -> None:
    original = tmp_path / "palette.png"
    with Image.new("P", (800, 800)) as image:
        image.putpalette([0, 0, 0, 151, 110, 90])
        ImageDraw.Draw(image).rectangle((200, 200, 600, 600), fill=1)
        image.save(original, transparency=0)
    target = tmp_path / "palette.webp"
    process_cover(original, target)
    with Image.open(target) as image, image.getchannel("A") as alpha:
        assert image.mode == "RGBA"
        assert alpha.getpixel((100, 100)) == 0
        assert alpha.getpixel((400, 400)) == 255


def test_cover_accepts_cmyk_jpeg(tmp_path: Path) -> None:
    original = tmp_path / "cmyk.jpg"
    with Image.new("CMYK", (800, 800), (0, 200, 255, 0)) as image:
        image.save(original)
    target = tmp_path / "rgb.webp"
    process_cover(original, target)
    with Image.open(target) as image:
        assert image.mode == "RGB" and image.size == (800, 800)


@pytest.mark.parametrize("case", ["small", "spoof", "damaged", "animated"])
def test_reject_invalid_images(tmp_path: Path, case: str) -> None:
    path = tmp_path / "cover.png"
    if case == "damaged":
        path.write_bytes(b"not an image")
    else:
        size = (599, 800) if case == "small" else (800, 800)
        with Image.new("RGB", size, "#121412") as image:
            if case == "animated":
                with Image.new("RGB", size, "#FAF9F5") as next_frame:
                    image.save(path, format="PNG", save_all=True, append_images=[next_frame])
            else:
                image.save(path, format="JPEG" if case == "spoof" else "PNG")
    with pytest.raises(PublisherError):
        validate_cover(path)


def test_image_pixel_budget_is_checked_before_transform(tmp_path: Path) -> None:
    path = tmp_path / "image.png"
    with Image.new("1", (5100, 5000)) as image:
        image.save(path)
    with pytest.raises(PublisherError, match="25 millions"):
        validate_cover(path)
