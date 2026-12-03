from typing import Protocol

from app.catalog.domain import CatalogSnapshot


class CatalogRepository(Protocol):
    def read(self) -> CatalogSnapshot: ...
