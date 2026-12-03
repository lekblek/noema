import os
from collections.abc import Callable
from pathlib import Path
from tempfile import NamedTemporaryFile
from threading import Lock
from time import sleep

from pydantic import ValidationError

from app.catalog.domain import CatalogSnapshot
from app.core.exceptions import CatalogUnavailable


def _retry_sharing_conflict[T](operation: Callable[[], T]) -> T:
    # Windows can deny a read or a replace while another handle is being closed.
    for _ in range(9):
        try:
            return operation()
        except PermissionError as error:
            if os.name != "nt" or getattr(error, "winerror", None) not in (None, 5, 32):
                raise
            sleep(0.01)
    return operation()


type Fingerprint = tuple[int, int, int, int, int]


def _fingerprint(info: os.stat_result) -> Fingerprint:
    return info.st_dev, info.st_ino, info.st_size, info.st_mtime_ns, info.st_ctime_ns


class LocalJsonCatalogRepository:
    def __init__(self, path: Path) -> None:
        self.path = path
        self._read_lock = Lock()
        self._cached: tuple[Fingerprint, CatalogSnapshot] | None = None

    def _read_version(self) -> CatalogSnapshot:
        # Key on the open file, including identity, so an atomic replacement is
        # observed without relying on a TTL or filesystem timestamp precision.
        with self._read_lock:
            with self.path.open("rb") as stream:
                version = _fingerprint(os.fstat(stream.fileno()))
                cached = self._cached
                if cached is not None and cached[0] == version:
                    return cached[1]
                data = stream.read()
                if version != _fingerprint(os.fstat(stream.fileno())):
                    raise CatalogUnavailable()
            snapshot = CatalogSnapshot.model_validate_json(data)
            self._cached = (version, snapshot)
            return snapshot

    def read(self) -> CatalogSnapshot:
        try:
            return _retry_sharing_conflict(self._read_version)
        except FileNotFoundError:
            return CatalogSnapshot()
        except (OSError, ValidationError) as error:
            raise CatalogUnavailable() from error

    def write(self, catalog: CatalogSnapshot) -> None:
        """Replace a complete snapshot. Concurrent readers see either complete version."""
        temporary: Path | None = None
        try:
            self.path.parent.mkdir(parents=True, exist_ok=True)
            with NamedTemporaryFile(dir=self.path.parent, suffix=".tmp", delete=False) as file:
                temporary = Path(file.name)
                file.write(catalog.model_dump_json(indent=2).encode("utf-8"))
                file.flush()
                os.fsync(file.fileno())
            source = temporary
            _retry_sharing_conflict(lambda: source.replace(self.path))
            temporary = None
        finally:
            if temporary is not None:
                temporary.unlink(missing_ok=True)
