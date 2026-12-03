import sys
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from app.catalog.local_repo import LocalJsonCatalogRepository
from app.core.config import Settings
from tests.demo_data import (
    ARCHIVED_SLUG,
    AUDIO,
    COVER,
    DRAFT_SLUG,
    FEATURED_AUDIO,
    FEATURED_COVER,
    FEATURED_SLUG,
    UNREFERENCED,
    copy_fixture,
    demo_catalog,
)

URL = f"/media/{FEATURED_AUDIO}"


def test_complete_audio_and_cover(client: TestClient) -> None:
    audio = client.get(URL)
    assert audio.status_code == 200
    assert audio.headers["accept-ranges"] == "bytes"
    assert audio.headers["cache-control"] == "no-cache"
    assert audio.headers["content-type"] == "audio/mp4"
    assert int(audio.headers["content-length"]) == AUDIO.stat().st_size
    assert audio.content == AUDIO.read_bytes()

    cover = client.get(f"/media/{FEATURED_COVER}")
    assert cover.status_code == 200
    assert cover.headers["content-type"] == "image/webp"
    assert cover.content == COVER.read_bytes()


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        ("bytes=0-1023", slice(0, 1024)),
        ("bytes=1024-", slice(1024, None)),
        ("bytes=-128", slice(-128, None)),
    ],
)
def test_valid_ranges(client: TestClient, value: str, expected: slice) -> None:
    body = AUDIO.read_bytes()
    response = client.get(URL, headers={"Range": value})
    start, end, _ = expected.indices(len(body))
    assert response.status_code == 206
    assert response.headers["Content-Range"] == f"bytes {start}-{end - 1}/{len(body)}"
    assert response.headers["Content-Length"] == str(end - start)
    assert response.headers["Accept-Ranges"] == "bytes"
    assert response.content == body[expected]


def test_multipart_ranges_and_if_range(client: TestClient) -> None:
    first = client.get(URL)
    tag = first.headers["etag"]
    multiple = client.get(URL, headers={"Range": "bytes=0-15,32-47"})
    assert multiple.status_code == 206
    assert "multipart/byteranges" in multiple.headers["Content-Type"]
    assert int(multiple.headers["content-length"]) == len(multiple.content)
    assert b"Content-Range: bytes 0-15/" in multiple.content
    assert b"Content-Range: bytes 32-47/" in multiple.content
    assert client.get(URL, headers={"Range": "bytes=0-15", "If-Range": tag}).status_code == 206
    assert (
        client.get(URL, headers={"Range": "bytes=0-15", "If-Range": '"stale"'}).status_code == 200
    )


@pytest.mark.parametrize("header", [None, "bytes=0-15", "bytes=1000000000-", "not-a-range"])
def test_head_returns_complete_metadata_and_ignores_range(
    client: TestClient, header: str | None
) -> None:
    response = client.head(URL, headers={"Range": header} if header is not None else None)
    assert response.status_code == 200
    assert response.content == b""
    assert response.headers["Content-Length"] == str(AUDIO.stat().st_size)
    assert "Content-Range" not in response.headers


@pytest.mark.parametrize("method", ["GET", "HEAD"])
def test_media_cache_revalidates_with_etag(client: TestClient, method: str) -> None:
    initial = client.get(URL)
    etag = initial.headers["ETag"]
    for validator in (etag, f'"a,bc", W/{etag}', "*"):
        cached = client.request(
            method, URL, headers={"Range": "bytes=0-15", "If-None-Match": validator}
        )
        assert cached.status_code == 304
        assert cached.content == b""
        assert cached.headers["ETag"] == etag
        assert cached.headers["Cache-Control"] == "no-cache"
        assert "Content-Range" not in cached.headers
    assert client.request(method, URL, headers={"If-None-Match": '"stale"'}).status_code == 200


def test_unknown_range_unit_returns_complete_media(client: TestClient) -> None:
    response = client.get(URL, headers={"Range": "items=0-32"})
    assert response.status_code == 200
    assert response.content == AUDIO.read_bytes()


@pytest.mark.parametrize("value", ["not-a-range", "bytes=20-10", "bytes=" + "1" * 1020])
def test_malformed_range(client: TestClient, value: str) -> None:
    response = client.get(URL, headers={"Range": value})
    assert response.status_code == 400
    assert response.json()["error"]["code"] == "INVALID_RANGE"
    assert response.headers["X-Request-ID"] == response.json()["error"]["request_id"]


def test_unsatisfiable_range(client: TestClient) -> None:
    length = AUDIO.stat().st_size
    response = client.get(URL, headers={"Range": f"bytes={length}-"})
    assert response.status_code == 416
    assert response.headers["Content-Range"] == f"bytes */{length}"
    assert response.headers["Accept-Ranges"] == "bytes"
    assert response.json()["error"]["code"] == "INVALID_RANGE"


@pytest.mark.parametrize(
    "key",
    [
        f"audio/{DRAFT_SLUG}/v1/{DRAFT_SLUG}.m4a",
        f"covers/{DRAFT_SLUG}/v1/cover-32.webp",
        f"audio/{ARCHIVED_SLUG}/v1/{ARCHIVED_SLUG}.m4a",
        f"covers/{ARCHIVED_SLUG}/v1/cover-32.webp",
        UNREFERENCED,
        "private/notes.txt",
        "audio/absent/v1/manquant.m4a",
        "audio/%2e%2e/private/notes.txt",
        "%2Fetc/passwd",
        "audio/%2e%2e%5cprivate%5cnotes.txt",
        "C%3A%5Cmedia%5Cfile.m4a",
        "audio/episode/v1/tone.m4a%00",
        "audio/episode/v1/con.m4a",
    ],
)
def test_unapproved_paths_are_not_public(client: TestClient, key: str) -> None:
    response = client.get(f"/media/{key}")
    assert response.status_code == 404
    assert response.json()["error"]["code"] == "MEDIA_NOT_FOUND"


def test_missing_file_and_invalid_signature(client: TestClient, settings: Settings) -> None:
    path = settings.local_media_root / FEATURED_AUDIO
    path.unlink()
    assert client.get(URL).status_code == 404
    path.write_text("not audio", encoding="ascii")
    assert client.get(URL).status_code == 404


def test_external_directory_alias_cannot_serve_published_key(
    client: TestClient, settings: Settings, tmp_path: Path
) -> None:
    media_path = settings.local_media_root / FEATURED_AUDIO
    media_path.unlink()
    media_path.parent.rmdir()
    outside = tmp_path / "outside"
    copy_fixture(outside, media_path.name, AUDIO)

    if sys.platform == "win32":
        from _winapi import CreateJunction

        # Junctions exercise Windows reparse-point resolution without administrator privileges.
        CreateJunction(str(outside), str(media_path.parent))
    else:
        media_path.parent.symlink_to(outside, target_is_directory=True)

    assert media_path.read_bytes() == AUDIO.read_bytes()
    assert client.get(URL).status_code == 404


def test_archiving_revokes_access_even_with_a_previously_valid_etag(
    client: TestClient, settings: Settings
) -> None:
    first = client.get(URL)
    assert first.status_code == 200
    snapshot = demo_catalog()
    LocalJsonCatalogRepository(settings.local_catalog_path).write(
        snapshot.model_copy(
            update={
                "episodes": tuple(
                    episode.model_copy(update={"status": "archived"})
                    if episode.slug == FEATURED_SLUG
                    else episode
                    for episode in snapshot.episodes
                )
            }
        )
    )
    assert client.get(URL, headers={"If-None-Match": first.headers["etag"]}).status_code == 404
