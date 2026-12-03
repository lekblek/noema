from datetime import UTC, datetime
from typing import Annotated, Literal, Self

from pydantic import (
    AwareDatetime,
    BaseModel,
    ConfigDict,
    StringConstraints,
    field_validator,
    model_validator,
)
from pydantic.types import NonNegativeInt, PositiveInt

from app.media.storage import media_type

SLUG_PATTERN = r"^[a-z0-9]+(?:-[a-z0-9]+)*$"
type Slug = Annotated[str, StringConstraints(max_length=120, pattern=SLUG_PATTERN)]
type ShortText = Annotated[
    str, StringConstraints(strip_whitespace=True, min_length=1, max_length=300)
]
type LongText = Annotated[
    str, StringConstraints(strip_whitespace=True, min_length=1, max_length=20_000)
]
type EpisodeStatus = Literal["draft", "published", "archived"]
type AudioMime = Literal["audio/mp4", "audio/mpeg"]


class DomainModel(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True, strict=True)


class Theme(DomainModel):
    id: Slug
    slug: Slug
    name: ShortText
    description: LongText
    sort_order: NonNegativeInt
    episode_count: NonNegativeInt = 0


class EditorialQuote(DomainModel):
    id: Slug
    text: LongText
    attribution: ShortText
    is_active: bool = False


class EpisodeEditorial(DomainModel):
    slug: Slug
    number: PositiveInt
    title: ShortText
    summary: LongText
    argument: LongText
    speaker: ShortText
    theme_id: Slug
    concepts: tuple[ShortText, ...] = ()
    questions: tuple[LongText, ...] = ()
    cover_alt: ShortText | None = None
    published_at: AwareDatetime | None = None
    is_featured: bool = False

    @field_validator("published_at")
    @classmethod
    def in_utc(cls, value: datetime | None) -> datetime | None:
        if value is None:
            return None
        try:
            return value.astimezone(UTC)
        except OverflowError as error:
            raise ValueError("La date de publication doit être représentable en UTC.") from error


class Episode(EpisodeEditorial):
    id: Slug
    duration_seconds: PositiveInt | None = None
    audio_key: str | None = None
    cover_key: str | None = None
    audio_mime_type: AudioMime | None = None
    audio_size_bytes: PositiveInt | None = None
    status: EpisodeStatus = "draft"

    @model_validator(mode="after")
    def validate_media(self) -> Self:
        if self.audio_key is not None:
            mime = media_type(self.audio_key)
            if not mime.startswith("audio/") or (
                self.audio_mime_type is not None and self.audio_mime_type != mime
            ):
                raise ValueError("La clé audio et le type MIME doivent correspondre.")
        if self.cover_key is not None and not media_type(self.cover_key).startswith("image/"):
            raise ValueError("La couverture doit désigner une image.")
        if self.status == "published" and any(
            value is None
            for value in (
                self.duration_seconds,
                self.audio_key,
                self.cover_key,
                self.cover_alt,
                self.audio_mime_type,
                self.audio_size_bytes,
                self.published_at,
            )
        ):
            raise ValueError("Les métadonnées média et la date de publication sont obligatoires.")
        return self


class CatalogSnapshot(DomainModel):
    themes: tuple[Theme, ...] = ()
    episodes: tuple[Episode, ...] = ()
    quotes: tuple[EditorialQuote, ...] = ()

    @model_validator(mode="after")
    def validate_references(self) -> Self:
        themes = {theme.id for theme in self.themes}
        if (
            len(themes) != len(self.themes)
            or len({theme.slug for theme in self.themes}) != len(self.themes)
            or len({episode.id for episode in self.episodes}) != len(self.episodes)
            or len({episode.slug for episode in self.episodes}) != len(self.episodes)
            or len({quote.id for quote in self.quotes}) != len(self.quotes)
        ):
            raise ValueError("Les identifiants et slugs doivent être uniques par collection.")
        if any(episode.theme_id not in themes for episode in self.episodes):
            raise ValueError("Un épisode référence un thème inconnu.")
        if (
            sum(episode.is_featured for episode in self.episodes if episode.status == "published")
            > 1
        ):
            raise ValueError("Un seul épisode publié peut être mis en avant.")
        if sum(quote.is_active for quote in self.quotes) > 1:
            raise ValueError("Une seule citation active est autorisée.")
        return self
