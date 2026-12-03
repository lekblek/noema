from collections.abc import Generator
from contextlib import contextmanager, suppress
from dataclasses import dataclass
from os import fsync
from pathlib import Path
from tempfile import NamedTemporaryFile, TemporaryDirectory
from typing import Annotated
from uuid import uuid4

from app.catalog.domain import CatalogSnapshot, EditorialQuote, Episode, Slug, Theme
from app.catalog.local_repo import LocalJsonCatalogRepository
from app.media.local_storage import LocalMediaStorage
from app.media.storage import media_type
from filelock import FileLock, Timeout
from pydantic import BaseModel, ConfigDict, StringConstraints, ValidationError

from publisher.audio_processor import AudioAnalysis, AudioProcessor
from publisher.config import PublisherSettings
from publisher.errors import PublisherError
from publisher.image_processor import process_cover, validate_cover
from publisher.paths import plain_path, snapshot_file
from publisher.validator import (
    MIB,
    EpisodeInput,
    EpisodeSource,
    load_document,
    validate_catalog,
    validate_source,
)


class ThemeSeed(BaseModel):
    model_config = ConfigDict(strict=True, extra="forbid")
    themes: tuple[Theme, ...]
    quotes: tuple[EditorialQuote, ...] = ()


class Intent(BaseModel):
    model_config = ConfigDict(strict=True, extra="forbid")
    token: Annotated[str, StringConstraints(pattern=r"^[a-f0-9]{32}$")]
    slug: Slug
    media_root: str

    @property
    def keys(self) -> tuple[str, str]:
        return (
            f"audio/{self.slug}/v{self.token}/{self.slug}.m4a",
            f"covers/{self.slug}/v{self.token}/cover-800.webp",
        )


@dataclass(frozen=True)
class ValidationReport:
    source: EpisodeSource
    theme: Theme
    audio: AudioAnalysis
    cover_size: tuple[int, int]


@dataclass(frozen=True)
class PublicationReport:
    episode: Episode
    theme: Theme
    cover_size_bytes: int
    duration: float
    bitrate: int | None
    loudness: float
    true_peak: float
    loudness_range: float
    url: str | None
    dry_run: bool


class Publisher:
    def __init__(self, settings: PublisherSettings) -> None:
        if settings.noema_env not in ("local", "test"):
            raise PublisherError(
                "La publication privée de cette version utilise le stockage local."
            )
        self.settings = settings
        self.repository = LocalJsonCatalogRepository(settings.local_catalog_path)
        self.storage = LocalMediaStorage(settings.local_media_root, settings.public_media_base_url)
        self.journals = self.repository.path.with_name(f".{self.repository.path.name}.publication")

    def _preflight(self, source: EpisodeSource, intent: Intent) -> Theme:
        theme = validate_catalog(source.editorial, self.repository.read())
        for key in intent.keys:
            try:
                media_type(key)
            except ValueError as error:
                raise PublisherError(
                    "Le slug ne peut pas être utilisé sur le stockage local."
                ) from error
        return theme

    def validate(self, folder: Path) -> ValidationReport:
        source = validate_source(folder, self.settings)
        theme = self._preflight(source, self._intent(source.editorial))
        with TemporaryDirectory(prefix="noema-validation-") as directory:
            audio_input, cover_input = self._snapshot_inputs(source, Path(directory))
            dimensions = validate_cover(cover_input)
            audio = AudioProcessor(self.settings).inspect(audio_input)
        return ValidationReport(source, theme, audio, dimensions)

    def _snapshot_inputs(self, source: EpisodeSource, workspace: Path) -> tuple[Path, Path]:
        return (
            snapshot_file(
                source.audio,
                workspace / f"source{source.audio.suffix}",
                self.settings.publisher_max_audio_mb * MIB,
            ),
            snapshot_file(
                source.cover,
                workspace / f"source{source.cover.suffix}",
                self.settings.publisher_max_cover_mb * MIB,
            ),
        )

    def _intent(self, editorial: EpisodeInput) -> Intent:
        return Intent(token=uuid4().hex, slug=editorial.slug, media_root=str(self.storage.root))

    @contextmanager
    def _write_lock(self) -> Generator[None]:
        self.journals.mkdir(mode=0o700, parents=True, exist_ok=True)
        plain_path(self.journals, directory=True)
        lock_path = self.journals / "writer.lock"
        if lock_path.exists() or lock_path.is_symlink():
            plain_path(lock_path)
        try:
            with FileLock(
                lock_path, timeout=self.settings.publisher_lock_timeout_seconds, mode=0o600
            ):
                yield
        except Timeout as error:
            raise PublisherError(
                "Le catalogue est déjà utilisé par un autre éditeur.", 3
            ) from error

    def _write_intent(self, intent: Intent) -> Path:
        path = self.journals / f"{intent.token}.json"
        temporary: Path | None = None
        try:
            with NamedTemporaryFile(
                dir=self.journals, prefix="intent-", suffix=".tmp", delete=False
            ) as output:
                temporary = Path(output.name)
                output.write(intent.model_dump_json().encode("utf-8"))
                output.flush()
                fsync(output.fileno())
            temporary.replace(path)
            return path
        finally:
            if temporary is not None:
                temporary.unlink(missing_ok=True)

    def _reconcile(self, path: Path, intent: Intent, snapshot: CatalogSnapshot) -> None:
        if path.name != f"{intent.token}.json" or Path(intent.media_root) != self.storage.root:
            raise PublisherError("Journal inattendu. Vérifier le catalogue et sa racine média.", 5)
        referenced = {
            key for episode in snapshot.episodes for key in (episode.audio_key, episode.cover_key)
        }
        for key in intent.keys:
            if key not in referenced:
                self.storage.delete_object(key)
        path.unlink()

    def _recover(self, snapshot: CatalogSnapshot) -> None:
        for journal in sorted(self.journals.glob("*.json")):
            try:
                path = plain_path(journal)
                with path.open("rb") as source:
                    intent = Intent.model_validate_json(source.read(8193))
            except (ValidationError, OSError, PublisherError) as error:
                raise PublisherError(
                    f"Journal de publication illisible : {journal.name}.", 5
                ) from error
            self._reconcile(path, intent, snapshot)
        for unfinished in self.journals.glob("intent-*.tmp"):
            plain_path(unfinished).unlink()

    @staticmethod
    def _append(snapshot: CatalogSnapshot, episode: Episode) -> CatalogSnapshot:
        return CatalogSnapshot(
            themes=snapshot.themes,
            quotes=snapshot.quotes,
            episodes=(*snapshot.episodes, episode),
        )

    def _commit(
        self,
        intent: Intent,
        editorial: EpisodeInput,
        episode: Episode,
        audio: Path,
        cover: Path,
    ) -> Theme:
        keys = intent.keys
        with self._write_lock():
            previous = self.repository.read()
            self._recover(previous)
            theme = validate_catalog(editorial, previous)
            updated = self._append(previous, episode)
            if any(self.storage.has_object(key) for key in keys):
                raise PublisherError("Un média occupe déjà la destination de publication.", 3)
            journal = self._write_intent(intent)
            try:
                self.storage.put_object(keys[0], audio, "audio/mp4")
                self.storage.put_object(keys[1], cover, "image/webp")
                self.repository.write(updated)
            except Exception as error:
                try:
                    current = self.repository.read()
                    visible = episode in current.episodes
                    if not visible:
                        self._reconcile(journal, intent, current)
                except Exception as rollback_error:
                    raise PublisherError(
                        "Publication interrompue. Le journal a été conservé pour la reprise.",
                        5,
                    ) from rollback_error
                if not visible:
                    raise PublisherError(
                        "Écriture interrompue. Le catalogue et les médias ont été réconciliés.",
                        5,
                    ) from error
            # The commit is visible. A retained journal is safe to reconcile next time.
            with suppress(OSError):
                journal.unlink(missing_ok=True)
            return theme

    def publish(self, folder: Path, *, dry_run: bool = False) -> PublicationReport:
        source = validate_source(folder, self.settings)
        editorial = source.editorial
        intent = self._intent(editorial)
        self._preflight(source, intent)
        audio_key, cover_key = intent.keys
        processor = AudioProcessor(self.settings)
        with TemporaryDirectory(prefix="noema-publication-") as directory:
            workspace = Path(directory)
            audio_input, cover_input = self._snapshot_inputs(source, workspace)
            cover = workspace / "cover.webp"
            cover_bytes = process_cover(cover_input, cover)
            audio = processor.process(
                audio_input,
                workspace / "episode.m4a",
                processor.inspect(audio_input),
            )
            episode = Episode(
                **editorial.model_dump(),
                id=editorial.slug,
                status="published",
                duration_seconds=audio.duration_seconds,
                audio_key=audio_key,
                cover_key=cover_key,
                audio_mime_type="audio/mp4",
                audio_size_bytes=audio.probe.format.size,
            )
            if dry_run:
                current = self.repository.read()
                theme = validate_catalog(editorial, current)
                self._append(current, episode)
                if any(self.storage.has_object(key) for key in intent.keys):
                    raise PublisherError("Un média occupe déjà la destination de publication.", 3)
            else:
                theme = self._commit(intent, editorial, episode, audio.path, cover)
            base_url = self.settings.publisher_api_base_url
            return PublicationReport(
                episode=episode,
                theme=theme,
                cover_size_bytes=cover_bytes,
                duration=audio.probe.format.duration,
                bitrate=audio.probe.streams[0].bit_rate,
                loudness=audio.loudness.input_i,
                true_peak=audio.loudness.input_tp,
                loudness_range=audio.loudness.input_lra,
                url=f"{base_url}/episodes/{episode.slug}" if base_url else None,
                dry_run=dry_run,
            )

    def seed_themes(self, seed_file: Path) -> tuple[int, int, bool]:
        seed = ThemeSeed.model_validate_json(load_document(seed_file))
        # Validate duplicates in the input before merging it into the existing snapshot.
        CatalogSnapshot(themes=seed.themes, quotes=seed.quotes)
        with self._write_lock():
            previous = self.repository.read()
            self._recover(previous)
            themes = {theme.id: theme for theme in previous.themes}
            themes.update((theme.id, theme) for theme in seed.themes)
            has_active = any(quote.is_active for quote in seed.quotes)
            quotes = {
                quote.id: quote.model_copy(update={"is_active": False})
                if has_active and quote.is_active
                else quote
                for quote in previous.quotes
            }
            quotes.update((quote.id, quote) for quote in seed.quotes)
            updated = CatalogSnapshot(
                themes=tuple(themes.values()),
                quotes=tuple(quotes.values()),
                episodes=previous.episodes,
            )
            changed = updated != previous
            if changed:
                try:
                    self.repository.write(updated)
                except OSError:
                    if self.repository.read() != updated:
                        raise
        return len(updated.themes), len(updated.quotes), changed
