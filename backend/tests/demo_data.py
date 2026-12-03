"""Fictional catalog and synthetic media for tests and local HTTP verification."""

from argparse import ArgumentParser
from datetime import UTC, datetime
from pathlib import Path
from shutil import copyfile

from app.catalog.domain import CatalogSnapshot, EditorialQuote, Episode, EpisodeStatus, Theme
from app.catalog.local_repo import LocalJsonCatalogRepository

FIXTURES = Path(__file__).with_name("fixtures")
AUDIO = FIXTURES / "tone.m4a"
COVER = FIXTURES / "cover.webp"
FEATURED_SLUG = "le-temps-interieur"
FEATURED_AUDIO = f"audio/{FEATURED_SLUG}/v1/{FEATURED_SLUG}.m4a"
FEATURED_COVER = f"covers/{FEATURED_SLUG}/v1/cover-32.webp"
DRAFT_SLUG = "manuscrit-prive"
ARCHIVED_SLUG = "ancien-episode"
UNREFERENCED = "audio/hors-catalogue/v1/son.m4a"


def example_episode(
    number: int,
    slug: str,
    title: str,
    theme_id: str,
    *,
    day: int,
    status: EpisodeStatus = "published",
    featured: bool = False,
    concepts: tuple[str, ...] = ("Attention",),
) -> Episode:
    return Episode(
        id=f"ep-{number:03}",
        slug=slug,
        number=number,
        title=title,
        summary="Qu'apprend-on en prêtant attention à l'instant ?",
        argument="Supposons que l'attente révèle une autre expérience de la durée.",
        speaker="Élise Morel (personnage fictif)",
        theme_id=theme_id,
        concepts=concepts,
        questions=("L'attente change-t-elle notre rapport au temps ?",),
        duration_seconds=1,
        audio_key=f"audio/{slug}/v1/{slug}.m4a",
        cover_key=f"covers/{slug}/v1/cover-32.webp",
        cover_alt="Carré sable sur fond sauge",
        audio_mime_type="audio/mp4",
        audio_size_bytes=AUDIO.stat().st_size,
        published_at=datetime(2026, 11, day, 8, tzinfo=UTC),
        is_featured=featured,
        status=status,
    )


def demo_catalog() -> CatalogSnapshot:
    return CatalogSnapshot(
        themes=(
            Theme(
                id="temps",
                slug="temps-et-memoire",
                name="Temps et mémoire",
                description="Durée et souvenir.",
                sort_order=1,
            ),
            Theme(
                id="ethique",
                slug="ethique",
                name="Éthique",
                description="Choix et responsabilité.",
                sort_order=2,
            ),
            Theme(
                id="langage",
                slug="langage",
                name="Langage",
                description="Parole et silence.",
                sort_order=3,
            ),
        ),
        episodes=(
            example_episode(
                2,
                "memoire-vive",
                "Mémoire vive",
                "temps",
                day=19,
                concepts=("Mémoire", "Attention"),
            ),
            example_episode(
                1,
                FEATURED_SLUG,
                "Le temps intérieur",
                "temps",
                day=18,
                featured=True,
                concepts=("Durée", "Mémoire"),
            ),
            example_episode(
                3,
                "choisir-sans-certitude",
                "Choisir sans certitude",
                "ethique",
                day=19,
                concepts=("Responsabilité", "Attention"),
            ),
            example_episode(
                4,
                DRAFT_SLUG,
                "Manuscrit confidentiel",
                "langage",
                day=20,
                status="draft",
                concepts=("Inédit",),
            ),
            example_episode(
                5,
                ARCHIVED_SLUG,
                "Note archivée",
                "langage",
                day=21,
                status="archived",
                concepts=("Archive",),
            ),
        ),
        quotes=(
            EditorialQuote(
                id="ecouter-le-temps",
                text="L'attention donne une durée au silence.",
                attribution="Noema, texte de démonstration",
                is_active=True,
            ),
            EditorialQuote(id="note-inactive", text="Citation en réserve.", attribution="Noema"),
        ),
    )


def copy_fixture(root: Path, key: str, source: Path) -> Path:
    path = root / key
    path.parent.mkdir(parents=True, exist_ok=True)
    copyfile(source, path)
    return path


def create_demo_data(root: Path) -> None:
    if root.exists() and any(root.iterdir()):
        raise ValueError("Choisissez un répertoire vide dédié à la démonstration.")
    snapshot = demo_catalog()
    for episode in snapshot.episodes:
        if episode.audio_key and episode.cover_key:
            copy_fixture(root / "media", episode.audio_key, AUDIO)
            copy_fixture(root / "media", episode.cover_key, COVER)
    copy_fixture(root / "media", UNREFERENCED, AUDIO)
    copy_fixture(root / "media", "private/notes.txt", FIXTURES / "README.md")
    LocalJsonCatalogRepository(root / "catalog.json").write(snapshot)


def main() -> None:
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="répertoire vide réservé à la démonstration")
    args = parser.parse_args()
    directory: Path = args.directory
    create_demo_data(directory.resolve())


if __name__ == "__main__":
    main()
