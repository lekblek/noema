from collections.abc import Callable
from pathlib import Path
from typing import Never

import click
from app.core.exceptions import NoemaError
from pydantic import ValidationError

from publisher.config import PublisherSettings
from publisher.errors import PublisherError, terminal_text, validation_message
from publisher.pipeline import Publisher


def fail(error: PublisherError) -> Never:
    click.echo(f"Erreur — {terminal_text(str(error), multiline=True)}", err=True)
    raise click.exceptions.Exit(error.exit_code)


def run_command(operation: Callable[[Publisher], None]) -> None:
    try:
        operation(Publisher(PublisherSettings()))
    except PublisherError as error:
        fail(error)
    except NoemaError as error:
        fail(PublisherError(error.message, 3))
    except ValidationError as error:
        fail(PublisherError(validation_message(error)))
    except (OSError, ValueError, RuntimeError) as error:
        fail(PublisherError(f"Opération locale impossible. {error}", 5))


@click.group(context_settings={"help_option_names": ["-h", "--help"]})
def main() -> None:
    """Préparer et publier des épisodes Noema sur le stockage local."""


@main.command()
@click.argument("dossier", type=click.Path(file_okay=False, path_type=Path))
def validate(dossier: Path) -> None:
    """Valider un dossier éditorial et inspecter intégralement ses médias."""

    def operation(publisher: Publisher) -> None:
        report = publisher.validate(dossier)
        stream = report.audio.probe.streams[0]
        width, height = report.cover_size
        click.echo(f"Épisode valide — {terminal_text(report.source.editorial.title)}")
        click.echo(f"Thème — {terminal_text(report.theme.name)}")
        click.echo(
            f"Audio — {terminal_text(report.audio.probe.format.format_name)}, "
            f"{terminal_text(stream.codec_name)}, "
            f"{report.audio.probe.format.duration:.2f} s, {stream.sample_rate} Hz, "
            f"{stream.channels} canal(aux), {report.audio.probe.format.size} octets"
        )
        click.echo(f"Couverture — {width} × {height} pixels")

    run_command(operation)


@main.command()
@click.argument("dossier", type=click.Path(file_okay=False, path_type=Path))
@click.option("--dry-run", is_flag=True, help="Traiter et vérifier les médias sans publier.")
def publish(dossier: Path, dry_run: bool) -> None:
    """Préparer les médias et publier un nouvel épisode."""

    def operation(publisher: Publisher) -> None:
        report = publisher.publish(dossier, dry_run=dry_run)
        episode = report.episode
        click.echo("Simulation réussie" if report.dry_run else "Publication réussie")
        title, theme = terminal_text(episode.title), terminal_text(report.theme.name)
        click.echo(f"{episode.id} — {title} ({theme})")
        bitrate = f"{report.bitrate / 1000:.1f} kb/s" if report.bitrate else "débit non fourni"
        click.echo(
            f"Audio — {report.duration:.2f} s, M4A AAC-LC, {bitrate}, "
            f"{episode.audio_size_bytes} octets"
        )
        click.echo(
            f"Mesures — {report.loudness:.2f} LUFS, {report.true_peak:.2f} dBTP, "
            f"{report.loudness_range:.2f} LU"
        )
        click.echo(f"Couverture — WebP 800 × 800, {report.cover_size_bytes} octets")
        if report.url:
            label = "URL après publication" if report.dry_run else "URL de consultation"
            click.echo(f"{label} — {report.url}")

    run_command(operation)


@main.command("seed-themes")
@click.argument("fichier", type=click.Path(dir_okay=False, path_type=Path))
def seed_themes(fichier: Path) -> None:
    """Synchroniser les thèmes et les citations éditoriales."""

    def operation(publisher: Publisher) -> None:
        themes, quotes, changed = publisher.seed_themes(fichier)
        status = "Référentiel synchronisé" if changed else "Référentiel déjà à jour"
        click.echo(f"{status} — {themes} thèmes, {quotes} citations.")

    run_command(operation)


if __name__ == "__main__":
    main()
