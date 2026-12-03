from collections.abc import Iterator
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from app.core.config import Settings
from app.main import create_app
from tests.demo_data import create_demo_data
from tests.settings import IsolatedSettings


@pytest.fixture
def settings(tmp_path: Path) -> Settings:
    return IsolatedSettings(
        noema_env="test",
        noema_app_name="Noema",
        noema_log_level="WARNING",
        cors_allowed_origins=(),
        local_catalog_path=tmp_path / "catalog.json",
        local_media_root=tmp_path / "media",
        public_media_base_url="http://10.0.2.2:8000/media",
        catalog_requests_per_minute=600,
    )


@pytest.fixture
def demo(settings: Settings) -> None:
    create_demo_data(settings.local_catalog_path.parent)


@pytest.fixture
def client(settings: Settings, demo: None) -> Iterator[TestClient]:
    with TestClient(create_app(settings), follow_redirects=False) as client:
        yield client
