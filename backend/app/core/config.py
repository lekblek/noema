from pathlib import Path
from typing import Annotated, Literal
from urllib.parse import urlsplit

from pydantic import AnyHttpUrl, Field, TypeAdapter, field_validator
from pydantic_settings import BaseSettings, NoDecode, SettingsConfigDict


def _configuration_root() -> Path:
    checkout = Path(__file__).resolve().parents[3]
    if (checkout / "backend" / "pyproject.toml").is_file():
        return checkout
    return Path.cwd()


REPO_ROOT = _configuration_root()
HTTP_URL = TypeAdapter(AnyHttpUrl)


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=REPO_ROOT / ".env",
        env_file_encoding="utf-8",
        extra="ignore",
        frozen=True,
    )

    noema_env: Literal["local", "test", "staging", "prod"] = "local"
    noema_app_name: str = "Noema"
    noema_api_version: Literal["v1"] = "v1"
    noema_log_level: Literal["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"] = "INFO"
    noema_log_format: Literal["json", "pretty"] | None = None
    backend_host: str = "127.0.0.1"
    backend_port: int = Field(default=8000, ge=1, le=65535)
    catalog_backend: Literal["json"] = "json"
    media_storage_backend: Literal["local"] = "local"
    local_catalog_path: Path = REPO_ROOT / "data" / "local" / "catalog.json"
    local_media_root: Path = REPO_ROOT / "storage" / "media"
    public_media_base_url: str = "http://127.0.0.1:8000/media"
    cors_allowed_origins: Annotated[tuple[str, ...], NoDecode] = ()
    catalog_requests_per_minute: int = Field(default=600, ge=1, le=60_000)

    @field_validator("local_catalog_path", "local_media_root")
    @classmethod
    def absolute_path(cls, path: Path) -> Path:
        return (REPO_ROOT / path).resolve()

    @field_validator("public_media_base_url")
    @classmethod
    def public_media_url(cls, value: str) -> str:
        url = HTTP_URL.validate_python(value)
        if (
            url.username is not None
            or url.password is not None
            or url.query is not None
            or url.fragment is not None
            or (url.path or "").rstrip("/") != "/media"
        ):
            raise ValueError("Une URL HTTP(S) absolue terminant par /media est requise.")
        return str(url).rstrip("/")

    @field_validator("cors_allowed_origins", mode="before")
    @classmethod
    def split_origins(cls, value: object) -> object:
        if isinstance(value, str):
            return tuple(origin.strip() for origin in value.split(",") if origin.strip())
        return value

    @field_validator("cors_allowed_origins")
    @classmethod
    def validate_origins(cls, origins: tuple[str, ...]) -> tuple[str, ...]:
        result: list[str] = []
        for origin in origins:
            url = HTTP_URL.validate_python(origin)
            if (
                url.path not in (None, "/")
                or url.username is not None
                or url.password is not None
                or url.query is not None
                or url.fragment is not None
                or "*" in origin
            ):
                raise ValueError("Chaque origine CORS doit être une origine HTTP(S) explicite.")
            normalized = urlsplit(str(url))
            result.append(f"{normalized.scheme}://{normalized.netloc}")
        return tuple(dict.fromkeys(result))
