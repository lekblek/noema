import json
from datetime import UTC, datetime
from typing import Literal

import pytest
from pydantic import TypeAdapter, ValidationError

from app.catalog.domain import CatalogSnapshot, Episode, Theme
from app.catalog.schemas import Offset, PageSize
from tests.demo_data import demo_catalog


@pytest.mark.parametrize(
    ("field", "invalid"),
    [
        ("id", "../ep-01"),
        ("slug", "Accentué"),
        ("slug", "space slug"),
        ("number", 0),
        ("number", True),
        ("duration_seconds", 0),
        ("duration_seconds", "42"),
        ("status", "pending"),
        ("is_featured", "true"),
        ("audio_size_bytes", -1),
        ("audio_key", None),
        ("cover_key", "audio/episode/v1/episode.m4a"),
        ("audio_key", "audio/episode/v1/episode.html"),
        ("audio_mime_type", "audio/mpeg"),
        ("published_at", "2026-11-19T08:00:00"),
        ("published_at", "0001-01-01T00:00:00+01:00"),
        ("published_at", "9999-12-31T23:59:59-01:00"),
        ("published_at", 1000),
        ("cover_alt", "  "),
        ("concepts", [""]),
        ("speaker", " "),
    ],
)
def test_admissible_fields_for_a_published_episode(field: str, invalid: object) -> None:
    fields = demo_catalog().episodes[0].model_dump(mode="json")
    fields[field] = invalid
    with pytest.raises(ValidationError):
        Episode.model_validate_json(json.dumps(fields))


def test_utc_normalization() -> None:
    episode = demo_catalog().episodes[0]
    fields = episode.model_dump(mode="json")
    fields["published_at"] = "2026-11-19T09:00:00+01:00"
    normalized = Episode.model_validate_json(json.dumps(fields))
    assert normalized.published_at == datetime(2026, 11, 19, 8, tzinfo=UTC)
    assert normalized.model_dump(mode="json")["published_at"] == "2026-11-19T08:00:00Z"


def test_draft_can_be_incomplete() -> None:
    fields = demo_catalog().episodes[0].model_dump(mode="json")
    for field in ("duration_seconds", "published_at", "cover_key", "audio_key", "audio_size_bytes"):
        fields.pop(field)
    fields["status"] = "draft"
    assert Episode.model_validate_json(json.dumps(fields)).duration_seconds is None


@pytest.mark.parametrize("case", ["duplicate-slug", "theme-link", "featured", "active-quote"])
def test_catalog_cross_references(
    case: Literal["duplicate-slug", "theme-link", "featured", "active-quote"],
) -> None:
    snapshot = demo_catalog()
    themes, episodes, quotes = snapshot.themes, snapshot.episodes, snapshot.quotes
    match case:
        case "duplicate-slug":
            themes += (
                Theme(
                    id="autre",
                    slug=themes[0].slug,
                    name="Autre",
                    description="Description",
                    sort_order=0,
                ),
            )
        case "theme-link":
            themes = themes[1:]
        case "featured":
            episodes = (episodes[0].model_copy(update={"is_featured": True}), *episodes[1:])
        case "active-quote":
            quotes = (*quotes[:1], quotes[1].model_copy(update={"is_active": True}))
    with pytest.raises(ValidationError):
        CatalogSnapshot(themes=themes, episodes=episodes, quotes=quotes)


def test_page_schema_boundaries() -> None:
    assert TypeAdapter(PageSize).validate_python(50) == 50
    assert TypeAdapter(Offset).validate_python(0) == 0
    with pytest.raises(ValidationError):
        TypeAdapter(PageSize).validate_python(51)
    with pytest.raises(ValidationError):
        TypeAdapter(Offset).validate_python(-1)
