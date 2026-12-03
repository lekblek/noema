import re
import unicodedata
from collections import Counter
from collections.abc import Sequence
from datetime import UTC, datetime

from app.catalog.domain import CatalogSnapshot, Episode, Theme
from app.catalog.repository import CatalogRepository
from app.catalog.schemas import (
    EpisodeDetail,
    EpisodeDetailResponse,
    EpisodeListResponse,
    EpisodeSummary,
    QuoteItem,
    SanctuaryResponse,
    SearchResponse,
    ThemeItem,
    ThemeListResponse,
    ThemeReference,
)
from app.core.errors import NoemaError
from app.media.storage import MediaStorage

RECENT_LIMIT = 5
CONCEPT_LIMIT = 20
MIN_DATE = datetime.min.replace(tzinfo=UTC)


def normalize(value: str) -> str:
    folded = unicodedata.normalize("NFKD", value.casefold()).replace("œ", "oe").replace("æ", "ae")
    return "".join(char for char in folded if not unicodedata.combining(char))


def published_episodes(snapshot: CatalogSnapshot) -> list[Episode]:
    episodes = sorted(
        (episode for episode in snapshot.episodes if episode.status == "published"),
        key=lambda episode: episode.slug,
    )
    return sorted(episodes, key=lambda episode: episode.published_at or MIN_DATE, reverse=True)


class CatalogService:
    def __init__(self, repository: CatalogRepository, media: MediaStorage) -> None:
        self.repository = repository
        self.media = media

    def _summary(self, episode: Episode, theme: Theme) -> EpisodeSummary:
        duration = episode.duration_seconds
        audio_key = episode.audio_key
        cover_key = episode.cover_key
        cover_alt = episode.cover_alt
        mime = episode.audio_mime_type
        published_at = episode.published_at
        if (
            duration is None
            or audio_key is None
            or cover_key is None
            or cover_alt is None
            or mime is None
            or published_at is None
        ):
            raise ValueError("Métadonnées média incomplètes dans la projection publique.")
        return EpisodeSummary(
            id=episode.id,
            slug=episode.slug,
            number=episode.number,
            title=episode.title,
            summary=episode.summary,
            speaker=episode.speaker,
            duration_seconds=duration,
            theme=ThemeReference(id=theme.id, slug=theme.slug, name=theme.name),
            audio_url=self.media.resolve_public_url(audio_key),
            audio_mime_type=mime,
            cover_url=self.media.resolve_public_url(cover_key),
            cover_alt=cover_alt,
            published_at=published_at,
            is_featured=episode.is_featured,
        )

    def _summaries(
        self, episodes: Sequence[Episode], themes: dict[str, Theme]
    ) -> tuple[EpisodeSummary, ...]:
        return tuple(self._summary(episode, themes[episode.theme_id]) for episode in episodes)

    def sanctuary(self) -> SanctuaryResponse:
        snapshot = self.repository.read()
        episodes = published_episodes(snapshot)
        themes = {theme.id: theme for theme in snapshot.themes}
        featured = next((episode for episode in episodes if episode.is_featured), None)
        if featured is None and episodes:
            featured = episodes[0]
        recent = [episode for episode in episodes if episode != featured][:RECENT_LIMIT]
        quote = next((quote for quote in snapshot.quotes if quote.is_active), None)
        return SanctuaryResponse(
            featured_episode=self._summary(featured, themes[featured.theme_id])
            if featured
            else None,
            quote=QuoteItem(id=quote.id, text=quote.text, attribution=quote.attribution)
            if quote
            else None,
            recent_episodes=self._summaries(recent, themes),
        )

    def list_episodes(self, theme_slug: str | None, limit: int, offset: int) -> EpisodeListResponse:
        snapshot = self.repository.read()
        themes = {theme.id: theme for theme in snapshot.themes}
        episodes = published_episodes(snapshot)
        if theme_slug is not None:
            episodes = [
                episode for episode in episodes if themes[episode.theme_id].slug == theme_slug
            ]
        return EpisodeListResponse(
            episodes=self._summaries(episodes[offset : offset + limit], themes),
            limit=limit,
            offset=offset,
            total=len(episodes),
        )

    def detail(self, slug: str) -> EpisodeDetailResponse:
        snapshot = self.repository.read()
        for episode in snapshot.episodes:
            if episode.slug == slug and episode.status == "published":
                themes = {theme.id: theme for theme in snapshot.themes}
                summary = self._summary(episode, themes[episode.theme_id])
                return EpisodeDetailResponse(
                    episode=EpisodeDetail.model_validate(
                        {
                            **summary.model_dump(),
                            "argument": episode.argument,
                            "concepts": episode.concepts,
                            "questions": episode.questions,
                        }
                    )
                )
        raise NoemaError("EPISODE_NOT_FOUND", 404, "L'épisode demandé est introuvable.")

    def themes(self) -> ThemeListResponse:
        snapshot = self.repository.read()
        counts = Counter(
            episode.theme_id for episode in snapshot.episodes if episode.status == "published"
        )
        return ThemeListResponse(
            themes=tuple(
                ThemeItem(
                    id=theme.id,
                    slug=theme.slug,
                    name=theme.name,
                    description=theme.description,
                    sort_order=theme.sort_order,
                    episode_count=counts[theme.id],
                )
                for theme in sorted(
                    snapshot.themes, key=lambda theme: (theme.sort_order, theme.slug)
                )
            )
        )

    def search(self, query: str, limit: int) -> SearchResponse:
        terms = set(re.findall(r"[^\W_]+", normalize(query)))
        if not terms:
            raise NoemaError(
                "VALIDATION_ERROR", 422, "La recherche doit contenir un mot ou un chiffre."
            )
        snapshot = self.repository.read()
        themes = {theme.id: theme for theme in snapshot.themes}
        matches: list[Episode] = []
        for episode in published_episodes(snapshot):
            text = normalize(
                " ".join((episode.title, episode.summary, episode.speaker, *episode.concepts))
            )
            if all(term in text for term in terms):
                matches.append(episode)
                if len(matches) == limit:
                    break
        concepts: dict[str, str] = {}
        for episode in matches:
            for concept in episode.concepts:
                concepts.setdefault(normalize(concept), concept)
        return SearchResponse(
            episodes=self._summaries(matches, themes),
            related_concepts=tuple(concepts.values())[:CONCEPT_LIMIT],
        )

    def is_public_media(self, key: str) -> bool:
        return any(
            episode.status == "published" and key in (episode.audio_key, episode.cover_key)
            for episode in self.repository.read().episodes
        )
