import os
from collections.abc import Callable
from pathlib import Path
from tempfile import NamedTemporaryFile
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


class LocalJsonCatalogRepository:
    def __init__(self, path: Path) -> None:
        self.path = path

    def read(self) -> CatalogSnapshot:
        try:
            data = _retry_sharing_conflict(self.path.read_bytes)
        except FileNotFoundError:
            return CatalogSnapshot()
        except OSError as error:
            raise CatalogUnavailable() from error
        try:
            return CatalogSnapshot.model_validate_json(data)
        except ValidationError as error:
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
        finally:
            if temporary is not None:
                temporary.unlink(missing_ok=True)
