from typing import Annotated

from pydantic import AwareDatetime, BaseModel, Field
from pydantic.types import NonNegativeInt, PositiveInt

from app.catalog.domain import AudioMime, LongText, ShortText, Slug

DEFAULT_LIMIT = 20
MAX_LIMIT = 50
MAX_OFFSET = 1_000_000
MAX_QUERY_LENGTH = 100
type PageSize = Annotated[int, Field(ge=1, le=MAX_LIMIT)]
type Offset = Annotated[int, Field(ge=0, le=MAX_OFFSET)]
type MediaUrl = Annotated[str, Field(json_schema_extra={"format": "uri"})]


class ThemeReference(BaseModel):
    id: Slug
    slug: Slug
    name: ShortText


class ThemeItem(ThemeReference):
    description: LongText
    sort_order: NonNegativeInt
    episode_count: NonNegativeInt


class QuoteItem(BaseModel):
    id: Slug
    text: LongText
    attribution: ShortText


class EpisodeSummary(BaseModel):
    id: Slug
    slug: Slug
    number: PositiveInt
    title: ShortText
    summary: LongText
    speaker: ShortText
    theme: ThemeReference
    duration_seconds: PositiveInt
    audio_url: MediaUrl
    audio_mime_type: AudioMime
    cover_url: MediaUrl
    cover_alt: ShortText
    published_at: AwareDatetime
    is_featured: bool


class EpisodeDetail(EpisodeSummary):
    argument: LongText
    concepts: tuple[ShortText, ...]
    questions: tuple[LongText, ...]


class SanctuaryResponse(BaseModel):
    featured_episode: EpisodeSummary | None
    quote: QuoteItem | None
    recent_episodes: tuple[EpisodeSummary, ...]


class EpisodeListResponse(BaseModel):
    episodes: tuple[EpisodeSummary, ...]
    limit: PageSize
    offset: Offset
    total: NonNegativeInt


class EpisodeDetailResponse(BaseModel):
    episode: EpisodeDetail


class ThemeListResponse(BaseModel):
    themes: tuple[ThemeItem, ...]


class SearchResponse(BaseModel):
    episodes: tuple[EpisodeSummary, ...]
    related_concepts: tuple[ShortText, ...]
