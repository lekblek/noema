from fastapi.testclient import TestClient

from app.catalog.local_repo import LocalJsonCatalogRepository
from app.catalog.schemas import (
    EpisodeDetailResponse,
    EpisodeListResponse,
    SanctuaryResponse,
    SearchResponse,
    ThemeListResponse,
)
from app.core.config import Settings
from app.export_openapi import OPENAPI_PATH, render_openapi
from app.main import create_app
from tests.demo_data import ARCHIVED_SLUG, DRAFT_SLUG, FEATURED_SLUG, demo_catalog


def test_empty_startup_and_health(settings: Settings) -> None:
    with TestClient(create_app(settings)) as client:
        live = client.get("/health/live")
        assert live.json() == {"status": "ok"}
        assert live.headers["cache-control"] == "no-store"
        assert client.get("/health/ready").json() == {"status": "ready"}
        assert client.get("/v1/episodes").json() == {
            "episodes": [],
            "limit": 20,
            "offset": 0,
            "total": 0,
        }
        assert client.get("/v1/sanctuary").json() == {
            "featured_episode": None,
            "quote": None,
            "recent_episodes": [],
        }
        assert client.get("/v1/themes").json() == {"themes": []}
        assert client.get("/v1/search", params={"q": "temps"}).json() == {
            "episodes": [],
            "related_concepts": [],
        }


def test_corrupt_catalog_does_not_break_liveness(client: TestClient, settings: Settings) -> None:
    settings.local_catalog_path.write_text("broken catalog", encoding="utf-8")
    assert client.get("/health/live").status_code == 200
    for path in (
        "/health/ready",
        "/v1/sanctuary",
        "/v1/episodes",
        "/v1/themes",
        "/v1/search?q=test",
    ):
        response = client.get(path)
        assert response.status_code == 503
        assert response.headers["Cache-Control"] == "no-store"
        assert response.json()["error"]["code"] == "CATALOG_UNAVAILABLE"
        assert "broken catalog" not in response.text
        assert str(settings.local_catalog_path) not in response.text


def test_sanctuary_featured_quote_and_recent_order(client: TestClient) -> None:
    data = SanctuaryResponse.model_validate_json(client.get("/v1/sanctuary").content)
    assert data.featured_episode is not None
    assert data.featured_episode.slug == FEATURED_SLUG
    assert data.quote is not None
    assert data.quote.id == "ecouter-le-temps"
    assert [episode.slug for episode in data.recent_episodes] == [
        "choisir-sans-certitude",
        "memoire-vive",
    ]


def test_sanctuary_falls_back_to_latest(client: TestClient, settings: Settings) -> None:
    snapshot = demo_catalog()
    snapshot = snapshot.model_copy(
        update={
            "episodes": tuple(
                episode.model_copy(update={"is_featured": False}) for episode in snapshot.episodes
            )
        }
    )
    LocalJsonCatalogRepository(settings.local_catalog_path).write(snapshot)
    data = SanctuaryResponse.model_validate_json(client.get("/v1/sanctuary").content)
    assert data.featured_episode is not None
    assert data.featured_episode.slug == "choisir-sans-certitude"
    assert not data.featured_episode.is_featured
    assert len(data.recent_episodes) == 2


def test_episode_listing_filters_pages_and_resolves_theme_slug(client: TestClient) -> None:
    data = EpisodeListResponse.model_validate_json(client.get("/v1/episodes").content)
    assert [episode.slug for episode in data.episodes] == [
        "choisir-sans-certitude",
        "memoire-vive",
        FEATURED_SLUG,
    ]
    page = client.get("/v1/episodes", params={"theme": "temps-et-memoire", "limit": 1, "offset": 1})
    data = EpisodeListResponse.model_validate_json(page.content)
    assert data.total == 2
    assert (data.limit, data.offset) == (1, 1)
    assert [episode.slug for episode in data.episodes] == [FEATURED_SLUG]
    assert client.get("/v1/episodes", params={"offset": 3}).json()["episodes"] == []
    assert client.get("/v1/episodes", params={"theme": "inconnu"}).json()["total"] == 0


def test_detail_is_public_projection_with_configured_urls(client: TestClient) -> None:
    response = client.get(f"/v1/episodes/{FEATURED_SLUG}")
    episode = EpisodeDetailResponse.model_validate_json(response.content).episode
    assert episode.audio_url.startswith("http://10.0.2.2:8000/media/audio/")
    assert episode.cover_url.startswith("http://10.0.2.2:8000/media/covers/")
    assert episode.audio_mime_type == "audio/mp4"
    assert episode.theme.slug == "temps-et-memoire"
    assert episode.questions and episode.argument
    assert {"status", "audio_key", "cover_key"}.isdisjoint(response.json()["episode"])
    for slug in (DRAFT_SLUG, ARCHIVED_SLUG, "missing"):
        failure = client.get(f"/v1/episodes/{slug}")
        assert failure.status_code == 404
        assert failure.json()["error"]["code"] == "EPISODE_NOT_FOUND"


def test_exact_counts_ignore_non_public_episodes(client: TestClient) -> None:
    data = ThemeListResponse.model_validate_json(client.get("/v1/themes").content)
    assert [(theme.id, theme.episode_count) for theme in data.themes] == [
        ("temps", 2),
        ("ethique", 1),
        ("langage", 0),
    ]


def test_search_accent_case_concepts_and_private_exclusion(client: TestClient) -> None:
    response = client.get("/v1/search", params={"q": "MEMOIRE", "limit": 20})
    data = SearchResponse.model_validate_json(response.content)
    assert [episode.slug for episode in data.episodes] == ["memoire-vive", FEATURED_SLUG]
    assert data.related_concepts == ("Mémoire", "Attention", "Durée")
    assert (
        len(
            client.get("/v1/search", params={"q": "elise attention", "limit": 1}).json()["episodes"]
        )
        == 1
    )
    assert (
        client.get("/v1/search", params={"q": "RESPONSABILITE"}).json()["episodes"][0]["slug"]
        == "choisir-sans-certitude"
    )
    for query in ("confidentiel", "ARCHIVEE", "inédit"):
        assert client.get("/v1/search", params={"q": query}).json()["episodes"] == []


def test_pagination_and_query_bounds(client: TestClient) -> None:
    for query in ("limit=0", "limit=51", "offset=-1", "offset=1000001", "theme=BAD", "limit=1.2"):
        assert client.get(f"/v1/episodes?{query}").status_code == 422
    assert client.get("/v1/episodes/Invalide").status_code == 422
    for params in (
        {},
        {"q": ""},
        {"q": "   "},
        {"q": "---"},
        {"q": "x" * 101},
        {"q": "temps", "limit": "51"},
    ):
        assert client.get("/v1/search", params=params).status_code == 422


def test_etag_revalidation_and_catalog_change(client: TestClient, settings: Settings) -> None:
    url = "/v1/episodes"
    first = client.get(url)
    etag = first.headers["etag"]
    assert first.headers["cache-control"] == "public, max-age=60"

    for validator in (etag, f'"stale", W/{etag}', "*"):
        unchanged = client.get(url, headers={"If-None-Match": validator})
        assert unchanged.status_code == 304
        assert unchanged.content == b""
        assert unchanged.headers["etag"] == etag
        assert unchanged.headers["cache-control"] == first.headers["cache-control"]
        assert "x-request-id" in unchanged.headers

    assert client.get(f"{url}?limit=1").headers["etag"] != etag
    snapshot = demo_catalog()
    LocalJsonCatalogRepository(settings.local_catalog_path).write(
        snapshot.model_copy(update={"episodes": ()})
    )
    changed = client.get(url, headers={"If-None-Match": etag})
    assert changed.status_code == 200
    assert changed.headers["etag"] != etag
    assert changed.json()["total"] == 0


def test_openapi_export_matches_running_app(client: TestClient) -> None:
    import json

    generated = render_openapi()
    assert OPENAPI_PATH.read_bytes() == generated.encode("utf-8")
    spec = client.get("/openapi.json").json()
    assert spec == json.loads(generated)
    assert set(spec["paths"]) == {
        "/health/live",
        "/health/ready",
        "/v1/sanctuary",
        "/v1/episodes",
        "/v1/episodes/{slug}",
        "/v1/themes",
        "/v1/search",
        "/media/{path}",
    }
    paths = spec["paths"]
    for path, operations in paths.items():
        assert set(operations) == ({"get", "head"} if path == "/media/{path}" else {"get"})
    assert "ETag" in paths["/v1/episodes"]["get"]["responses"]["304"]["headers"]
    assert "Retry-After" in paths["/v1/episodes"]["get"]["responses"]["429"]["headers"]
    assert any(
        parameter["name"].lower() == "if-none-match"
        for parameter in paths["/v1/episodes"]["get"]["parameters"]
    )
    assert (
        paths["/v1/search"]["get"]["responses"]["422"]["content"]["application/json"]["schema"][
            "$ref"
        ]
        == "#/components/schemas/ErrorResponse"
    )
    media_get = paths["/media/{path}"]["get"]
    assert "audio/mp4" in media_get["responses"]["206"]["content"]
    assert {param["name"] for param in media_get["parameters"]} == {
        "path",
        "Range",
        "If-Range",
        "If-None-Match",
    }
    media_head = paths["/media/{path}"]["head"]
    assert "content" not in media_head["responses"]["200"]
    assert "ETag" in media_head["responses"]["304"]["headers"]


def test_swagger_assets_are_served_locally(client: TestClient) -> None:
    docs = client.get("/docs")
    assert docs.status_code == 200
    assert "http://" not in docs.text and "https://" not in docs.text
    assert '"validatorUrl": null' in docs.text
    for path, content_type in (
        ("/_docs/assets/swagger-ui.css", "text/css"),
        ("/_docs/assets/swagger-ui-bundle.js", "javascript"),
    ):
        assert path in docs.text
        response = client.get(path)
        assert response.status_code == 200
        assert content_type in response.headers["content-type"]
        assert len(response.content) > 10_000


def test_local_only_routes_disabled_in_staging(settings: Settings) -> None:
    settings = settings.model_copy(update={"noema_env": "staging"})
    with TestClient(create_app(settings)) as client:
        assert client.get("/health/live").status_code == 200
        assert client.get("/docs").status_code == 404
        assert client.get("/_docs/assets/swagger-ui.css").status_code == 404
        assert client.get("/openapi.json").status_code == 404
        assert client.get("/media/anything").status_code == 404
