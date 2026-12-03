from dataclasses import dataclass
from os import fsync, stat_result
from pathlib import Path
from shutil import copyfileobj

from app.media.storage import media_type


@dataclass(frozen=True)
class LocalMedia:
    path: Path
    stat: stat_result
    content_type: str


def matches_signature(content_type: str, header: bytes) -> bool:
    match content_type:
        case "audio/mp4":
            return header[4:8] == b"ftyp"
        case "audio/mpeg":
            return header.startswith(b"ID3") or (
                len(header) >= 2 and header[0] == 0xFF and header[1] & 0xE0 == 0xE0
            )
        case "image/webp":
            return header.startswith(b"RIFF") and header[8:12] == b"WEBP"
        case "image/png":
            return header.startswith(b"\x89PNG\r\n\x1a\n")
        case "image/jpeg":
            return header.startswith(b"\xff\xd8\xff")
        case _:
            return False


class LocalMediaStorage:
    def __init__(self, root: Path, public_base_url: str) -> None:
        self.root = root.resolve()
        self.public_base_url = public_base_url

    def resolve_public_url(self, key: str) -> str:
        media_type(key)
        return f"{self.public_base_url}/{key}"

    def _path(self, key: str) -> Path:
        media_type(key)
        path = self.root.joinpath(*key.split("/"))
        resolved = path.resolve()
        if resolved != path or not resolved.is_relative_to(self.root):
            raise ValueError("Chemin média hors stockage ou lien interdit.")
        return path

    def has_object(self, key: str) -> bool:
        return self._path(key).exists()

    def put_object(self, key: str, source_path: Path, content_type: str) -> str:
        if media_type(key) != content_type:
            raise ValueError("Le type MIME ne correspond pas à la clé média.")
        path = self._path(key)
        path.parent.mkdir(parents=True, exist_ok=True)
        created = False
        try:
            with source_path.open("rb") as source:
                if not matches_signature(content_type, source.read(16)):
                    raise ValueError("Signature média invalide.")
                source.seek(0)
                with path.open("xb") as destination:
                    created = True
                    copyfileobj(source, destination)
                    destination.flush()
                    fsync(destination.fileno())
        except OSError:
            if created:
                path.unlink(missing_ok=True)
            raise
        return self.resolve_public_url(key)

    def delete_object(self, key: str) -> None:
        path = self._path(key)
        path.unlink(missing_ok=True)

    def find(self, key: str) -> LocalMedia | None:
        try:
            content_type = media_type(key)
            path = self._path(key)
            if not path.is_file():
                return None
            with path.open("rb") as media:
                if not matches_signature(content_type, media.read(16)):
                    return None
            return LocalMedia(path=path, stat=path.stat(), content_type=content_type)
        except (OSError, ValueError, RuntimeError):
            return None

    def exists(self, key: str) -> bool:
        return self.find(key) is not None
