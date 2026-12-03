from collections.abc import Mapping


class NoemaError(Exception):
    def __init__(
        self,
        code: str,
        status_code: int,
        message: str,
        headers: Mapping[str, str] | None = None,
    ) -> None:
        super().__init__(message)
        self.code = code
        self.status_code = status_code
        self.message = message
        self.headers = headers


class CatalogUnavailable(NoemaError):
    def __init__(self) -> None:
        super().__init__("CATALOG_UNAVAILABLE", 503, "Le catalogue est momentanément indisponible.")
