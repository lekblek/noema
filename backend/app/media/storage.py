import re
from pathlib import Path
from typing import Protocol

AUDIO_TYPES = {".m4a": "audio/mp4", ".mp3": "audio/mpeg"}
COVER_TYPES = {
    ".webp": "image/webp",
    ".png": "image/png",
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
}
MEDIA_TYPES = AUDIO_TYPES | COVER_TYPES
SEGMENT = re.compile(r"[a-z0-9][a-z0-9_-]{0,127}(?:\.[a-z0-9]{1,4})?")
DEVICE_NAME = re.compile(r"con|prn|aux|nul|(?:com|lpt)[0-9]")


def media_type(key: str) -> str:
    parts = key.split("/")
    if (
        len(key) > 384
        or len(parts) < 3
        or any(not SEGMENT.fullmatch(part) for part in parts)
        or any(DEVICE_NAME.fullmatch(part.split(".", 1)[0]) for part in parts)
        or any("." in part for part in parts[:-1])
    ):
        raise ValueError("Clé média invalide.")
    types = {"audio": AUDIO_TYPES, "covers": COVER_TYPES}.get(parts[0], {})
    content_type = types.get(Path(parts[-1]).suffix)
    if content_type is None:
        raise ValueError("Format média non pris en charge.")
    return content_type


class MediaStorage(Protocol):
    def exists(self, key: str) -> bool: ...
    def resolve_public_url(self, key: str) -> str: ...
    def put_object(self, key: str, source_path: Path, content_type: str) -> str: ...
    def delete_object(self, key: str) -> None: ...
