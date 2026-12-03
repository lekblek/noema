from pathlib import Path
from typing import BinaryIO

import pytest

from app.media import local_storage
from app.media.local_storage import LocalMediaStorage
from tests.demo_data import AUDIO

KEY = "audio/test/v1/episode.m4a"


def test_store_rejects_overwrite_and_delete_is_idempotent(tmp_path: Path) -> None:
    storage = LocalMediaStorage(tmp_path / "media", "http://testserver/media")
    assert not storage.has_object(KEY)
    assert storage.put_object(KEY, AUDIO, "audio/mp4") == f"http://testserver/media/{KEY}"
    assert storage.has_object(KEY)
    assert storage.exists(KEY)
    before = (storage.root / KEY).read_bytes()
    with pytest.raises(FileExistsError):
        storage.put_object(KEY, AUDIO, "audio/mp4")
    assert (storage.root / KEY).read_bytes() == before
    storage.delete_object(KEY)
    storage.delete_object(KEY)
    assert not storage.has_object(KEY)
    assert AUDIO.read_bytes() == before


@pytest.mark.parametrize(
    ("source", "content_type", "message"),
    [
        ("correct", "image/webp", "MIME"),
        ("invalid", "audio/mp4", "Signature"),
    ],
)
def test_store_validates_type_before_exposing_file(
    tmp_path: Path,
    source: str,
    content_type: str,
    message: str,
) -> None:
    storage = LocalMediaStorage(tmp_path / "media", "http://testserver/media")
    invalid = tmp_path / "invalid.m4a"
    invalid.write_bytes(b"not media")
    with pytest.raises(ValueError, match=message):
        storage.put_object(KEY, AUDIO if source == "correct" else invalid, content_type)
    assert not storage.has_object(KEY)


def test_store_cleans_failed_copy(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    storage = LocalMediaStorage(tmp_path / "media", "http://testserver/media")

    def fail(_source: BinaryIO, destination: BinaryIO) -> None:
        destination.write(b"partial")
        raise OSError("simulated disk failure")

    monkeypatch.setattr(local_storage, "copyfileobj", fail)
    with pytest.raises(OSError, match="simulated"):
        storage.put_object(KEY, AUDIO, "audio/mp4")
    assert not storage.has_object(KEY)
