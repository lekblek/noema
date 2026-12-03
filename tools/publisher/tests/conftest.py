import json
from pathlib import Path

import pytest
from pydantic_settings import SettingsConfigDict

from publisher.config import PublisherSettings
from publisher.demo import SEED, synthesize
from publisher.pipeline import Publisher
from publisher.validator import load_document


class TestConfig(PublisherSettings):
    __test__ = False
    model_config = SettingsConfigDict(env_file=None)


@pytest.fixture
def settings(tmp_path: Path) -> PublisherSettings:
    return TestConfig(
        noema_env="test",
        local_catalog_path=tmp_path / "catalog" / "catalog.json",
        local_media_root=tmp_path / "media",
        public_media_base_url="http://testserver/media",
        publisher_api_base_url="http://testserver/v1",
        publisher_media_timeout_seconds=60,
    )


@pytest.fixture
def publisher(settings: PublisherSettings) -> Publisher:
    publisher = Publisher(settings)
    publisher.seed_themes(SEED / "themes.yaml")
    return publisher


def make_source(folder: Path, *, slug: str = "un-episode", featured: bool = False) -> Path:
    from PIL import Image

    folder.mkdir()
    fixture = SEED / "episodes" / "habiter-le-temps-present" / "episode.yaml"
    fields: dict[str, object] = json.loads(load_document(fixture))
    fields.update({"slug": slug, "is_featured": featured})
    (folder / "episode.json").write_text(json.dumps(fields, ensure_ascii=False), encoding="utf-8")
    synthesize(folder / "audio.wav", 310)
    with Image.new("RGB", (820, 660), "#2E4035") as image:
        image.save(folder / "cover.png")
    return folder


@pytest.fixture
def source(tmp_path: Path) -> Path:
    return make_source(tmp_path / "Épisode source avec espaces")
