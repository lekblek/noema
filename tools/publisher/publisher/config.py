from typing import Literal

from app.core.config import HTTP_URL, Settings
from pydantic import Field, field_validator


class PublisherSettings(Settings):
    ffmpeg_bin: str = "ffmpeg"
    ffprobe_bin: str = "ffprobe"
    publisher_audio_bitrate: Literal["128k"] = "128k"
    publisher_audio_sample_rate: Literal[44100] = 44100
    publisher_max_audio_mb: int = Field(default=250, ge=1, le=2048)
    publisher_max_cover_mb: int = Field(default=10, ge=1, le=50)
    publisher_media_timeout_seconds: int = Field(default=900, ge=1, le=7200)
    publisher_lock_timeout_seconds: int = Field(default=30, ge=1, le=300)
    publisher_api_base_url: str | None = None

    @field_validator("publisher_audio_sample_rate", mode="before")
    @classmethod
    def parse_sample_rate(cls, value: object) -> object:
        return 44100 if value == "44100" else value

    @field_validator("publisher_api_base_url", mode="before")
    @classmethod
    def api_url(cls, value: object) -> str | None:
        if value is None or value == "":
            return None
        url = HTTP_URL.validate_python(value)
        if (
            url.username is not None
            or url.password is not None
            or url.query is not None
            or url.fragment is not None
            or (url.path or "").rstrip("/") != "/v1"
        ):
            raise ValueError("L’URL de consultation doit se terminer par /v1.")
        return str(url).rstrip("/")
