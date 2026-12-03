import os
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from threading import Barrier

import pytest

from app.catalog.domain import CatalogSnapshot
from app.catalog.local_repo import LocalJsonCatalogRepository
from app.core.errors import CatalogUnavailable
from tests.demo_data import demo_catalog


def test_missing_and_empty_catalog(tmp_path: Path) -> None:
    repository = LocalJsonCatalogRepository(tmp_path / "new" / "catalog.json")
    assert repository.read() == CatalogSnapshot()
    repository.write(CatalogSnapshot())
    assert repository.read() == CatalogSnapshot()


@pytest.mark.parametrize("content", [b"", b"{", b"null", b'{"episodes":[{}]}', b"\xff"])
def test_invalid_catalog(tmp_path: Path, content: bytes) -> None:
    path = tmp_path / "catalog.json"
    path.write_bytes(content)
    with pytest.raises(CatalogUnavailable):
        LocalJsonCatalogRepository(path).read()


def test_unreadable_catalog(tmp_path: Path) -> None:
    path = tmp_path / "catalog.json"
    path.mkdir()
    with pytest.raises(CatalogUnavailable):
        LocalJsonCatalogRepository(path).read()


def test_failed_write_preserves_snapshot(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    existing = demo_catalog()
    repo = LocalJsonCatalogRepository(tmp_path / "catalog.json")
    repo.write(existing)

    def fail(_self: Path, _target: Path) -> Path:
        raise OSError("simulated failure")

    monkeypatch.setattr(Path, "replace", fail)
    with pytest.raises(OSError):
        repo.write(CatalogSnapshot())
    assert repo.read() == existing
    assert sorted(tmp_path.iterdir()) == [repo.path]


def test_cache_observes_replacement_at_same_size_and_mtime(tmp_path: Path) -> None:
    path = tmp_path / "catalog.json"
    repo = LocalJsonCatalogRepository(path)
    existing = demo_catalog()
    repo.write(existing)
    cached = repo.read()
    assert repo.read() is cached

    replacement = tmp_path / "replacement.json"
    first = path.read_bytes()
    second = first.replace(b'"ep-001"', b'"ep-999"')
    assert first != second and len(first) == len(second)
    replacement.write_bytes(second)
    original = path.stat()
    os.utime(replacement, ns=(original.st_atime_ns, original.st_mtime_ns))
    replacement.replace(path)
    assert repo.read() != cached
    assert any(episode.id == "ep-999" for episode in repo.read().episodes)


def test_cache_does_not_serve_old_catalog_after_removal_or_corruption(tmp_path: Path) -> None:
    path = tmp_path / "catalog.json"
    repo = LocalJsonCatalogRepository(path)
    repo.write(demo_catalog())
    assert repo.read().episodes
    path.write_bytes(b"{")
    with pytest.raises(CatalogUnavailable):
        repo.read()
    path.unlink()
    assert repo.read() == CatalogSnapshot()


def test_readers_see_complete_snapshots_during_writes(tmp_path: Path) -> None:
    existing = demo_catalog()
    updated = CatalogSnapshot(themes=existing.themes, quotes=existing.quotes)
    repo = LocalJsonCatalogRepository(tmp_path / "catalog.json")
    repo.write(existing)
    start = Barrier(5, timeout=10)

    def read_repeatedly() -> None:
        start.wait()
        for _ in range(80):
            assert repo.read() in (existing, updated)

    with ThreadPoolExecutor(max_workers=4) as executor:
        readers = [executor.submit(read_repeatedly) for _ in range(4)]
        start.wait()
        for _ in range(10):
            repo.write(updated)
            repo.write(existing)
        for reader in readers:
            reader.result(timeout=10)

    assert repo.read() == existing
    assert sorted(tmp_path.iterdir()) == [repo.path]
