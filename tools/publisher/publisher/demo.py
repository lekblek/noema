import math
import sys
import wave
from array import array
from pathlib import Path
from shutil import copyfile
from tempfile import mkdtemp

import click
from app.core.config import REPO_ROOT
from app.core.exceptions import NoemaError
from PIL import Image, ImageDraw
from pydantic import ValidationError

from publisher.audio_processor import AudioProcessor
from publisher.config import PublisherSettings
from publisher.errors import PublisherError, terminal_text, validation_message
from publisher.pipeline import Publisher

PALETTE = ("#121412", "#2E4035", "#DCC3A0", "#FAF9F5")
SEED = REPO_ROOT / "data" / "seed"


def synthesize(path: Path, frequency: int, seconds: int = 12) -> None:
    sample_rate = 44100
    with wave.open(str(path), "wb") as audio:
        audio.setparams((1, 2, sample_rate, 0, "NONE", "not compressed"))
        total = sample_rate * seconds
        for start in range(0, total, sample_rate):
            samples = array(
                "h",
                (
                    round(
                        4900
                        * min(1, index / 2205, (total - index) / 2205)
                        * math.sin(math.tau * frequency * index / sample_rate)
                    )
                    for index in range(start, min(start + sample_rate, total))
                ),
            )
            if sys.byteorder == "big":
                samples.byteswap()
            audio.writeframesraw(samples.tobytes())


def draw_cover(path: Path, index: int) -> None:
    with Image.new("RGB", (1000, 800), PALETTE[0]) as image:
        drawing = ImageDraw.Draw(image)
        edge = 100 + 35 * index
        drawing.rounded_rectangle((180, 100, 820, 700), radius=edge, fill=PALETTE[1])
        drawing.ellipse((edge + 150, 220, edge + 450, 520), fill=PALETTE[2])
        drawing.line((320, 565, 680, 565), fill=PALETTE[3], width=3 + index)
        image.save(path, format="PNG")


def powershell_value(path: Path) -> str:
    return "'" + str(path).replace("'", "''") + "'"


@click.command()
@click.option(
    "--output",
    type=click.Path(file_okay=False, path_type=Path),
    help="Nouveau répertoire réservé à la démonstration.",
)
def main(output: Path | None = None) -> None:
    """Générer et publier le catalogue fictif dans un répertoire isolé."""
    try:
        themes = SEED / "themes.yaml"
        episodes = sorted(SEED.glob("episodes/*/episode.yaml"))
        if not themes.is_file() or not episodes:
            raise PublisherError(
                "Sources de démonstration introuvables. "
                "Utiliser le dépôt Noema synchronisé avec uv."
            )
        settings = PublisherSettings(noema_env="local")
        versions = AudioProcessor(settings).versions()
        root = Path(mkdtemp(prefix="noema-demo-")) if output is None else output.absolute()
        if output is not None:
            root.mkdir(parents=True, exist_ok=False)
        root = root.resolve(strict=True)
        publisher = Publisher(
            settings.model_copy(
                update={
                    "local_catalog_path": root / "catalog.json",
                    "local_media_root": root / "media",
                }
            )
        )
        for version in versions:
            click.echo(terminal_text(version))
        publisher.seed_themes(themes)
        for index, metadata in enumerate(episodes):
            source = root / "sources" / metadata.parent.name
            source.mkdir(parents=True, exist_ok=False)
            copyfile(metadata, source / "episode.yaml")
            synthesize(source / "audio.wav", frequency=220 + 37 * index)
            draw_cover(source / "cover.png", index)
            report = publisher.publish(source)
            click.echo(
                f"{terminal_text(report.episode.title)} — {report.duration:.2f} s, "
                f"{report.loudness:.2f} LUFS, {report.true_peak:.2f} dBTP"
            )
    except ValidationError as error:
        raise click.ClickException(validation_message(error)) from error
    except (OSError, PublisherError, NoemaError) as error:
        raise click.ClickException(terminal_text(str(error), multiline=True)) from error
    click.echo(f"Démonstration — {root}")
    click.echo(f"$env:LOCAL_CATALOG_PATH = {powershell_value(root / 'catalog.json')}")
    click.echo(f"$env:LOCAL_MEDIA_ROOT = {powershell_value(root / 'media')}")
