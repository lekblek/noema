from pathlib import Path

import pytest
from pydantic import ValidationError
from pydantic_settings import SettingsConfigDict

from app.core.config import REPO_ROOT
from tests.settings import IsolatedSettings


def test_dotenv_and_environment_priority(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    dot_env = tmp_path / ".env"
    dot_env.write_text(
        "NOEMA_ENV=test\nBACKEND_PORT=8020\nLOCAL_CATALOG_PATH=./data/local/test.json\n"
        "LOCAL_MEDIA_ROOT=./storage/fixtures\nGCP_PROJECT_ID=unused\n"
        "CORS_ALLOWED_ORIGINS=http://127.0.0.1:9000, http://localhost:9000\n",
        encoding="utf-8",
    )
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("BACKEND_PORT", "8025")

    class DotEnvSettings(IsolatedSettings):
        model_config = SettingsConfigDict(env_file=dot_env)

    settings = DotEnvSettings()
    assert settings.noema_env == "test"
    assert settings.backend_port == 8025
    assert settings.local_catalog_path == REPO_ROOT / "data/local/test.json"
    assert settings.local_media_root == REPO_ROOT / "storage/fixtures"
    assert settings.cors_allowed_origins == ("http://127.0.0.1:9000", "http://localhost:9000")


@pytest.mark.parametrize(
    "value",
    [
        "//localhost/media",
        "file:///media",
        "http://127.0.0.1:8000/private",
        "https://editor:hidden@server.example/media",
        "http://localhost/media?token=sample",
        "http://localhost/media#fragment",
    ],
)
def test_invalid_media_base_url(value: str) -> None:
    with pytest.raises(ValidationError):
        IsolatedSettings(public_media_base_url=value)


def test_media_base_url_is_independent_of_bind_host() -> None:
    settings = IsolatedSettings(
        backend_host="127.0.0.1",
        public_media_base_url="http://10.0.2.2:8000/media/",
    )
    assert settings.backend_host == "127.0.0.1"
    assert settings.public_media_base_url == "http://10.0.2.2:8000/media"


@pytest.mark.parametrize(
    "origin",
    [
        "*",
        "https://*.example.org",
        "http://localhost:3000/path",
        "http://localhost:3000?x=1",
    ],
)
def test_cors_origins_must_be_explicit(origin: str) -> None:
    with pytest.raises(ValidationError):
        IsolatedSettings(cors_allowed_origins=(origin,))


def test_invalid_port_rejected(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("BACKEND_PORT", "70000")
    with pytest.raises(ValidationError):
        IsolatedSettings()
