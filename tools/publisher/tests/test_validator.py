import json
import sys
from datetime import UTC, datetime
from pathlib import Path

import pytest

from publisher import pipeline
from publisher.audio_processor import AudioAnalysis, AudioProcessor
from publisher.config import PublisherSettings
from publisher.demo import SEED
from publisher.errors import PublisherError
from publisher.pipeline import Publisher
from publisher.validator import EpisodeSource, load_document, validate_source


def mutate(folder: Path, **changes: object) -> None:
    path = folder / "episode.json"
    fields: dict[str, object] = json.loads(path.read_text(encoding="utf-8"))
    fields.update(changes)
    path.write_text(json.dumps(fields), encoding="utf-8")


def test_json_yaml_and_utc(source: Path, publisher: Publisher) -> None:
    item = publisher.validate(source)
    assert item.source.editorial.slug == "un-episode"
    assert item.audio.probe.format.duration == 12
    assert item.cover_size == (820, 660)
    (source / "episode.json").unlink()
    (source / "episode.yaml").write_text(
        (SEED / "episodes/habiter-le-temps-present/episode.yaml")
        .read_text(encoding="utf-8")
        .replace("2026-12-01T08:00:00Z", "2026-12-01T09:00:00+01:00"),
        encoding="utf-8",
    )
    assert validate_source(source, publisher.settings).editorial.published_at == (
        datetime(2026, 12, 1, 8, tzinfo=UTC)
    )


@pytest.mark.parametrize(
    ("field", "value"),
    [
        ("slug", "../hors"),
        ("slug", "Épisode"),
        ("number", "1"),
        ("number", 0),
        ("title", ""),
        ("title", "x" * 301),
        ("summary", False),
        ("published_at", "2026-12-01"),
        ("published_at", None),
        ("is_featured", "true"),
        ("questions", [""]),
        ("cover_alt", None),
        ("audio_url", "https://invalid.example"),
    ],
)
def test_invalid_editorial_fields(
    source: Path,
    publisher: Publisher,
    field: str,
    value: object,
) -> None:
    mutate(source, **{field: value})
    with pytest.raises(PublisherError):
        validate_source(source, publisher.settings)


@pytest.mark.parametrize(
    "body",
    [
        "!!python/name:builtins.print",
        "slug: first\nslug: second",
        "first: &value [one, two]\nsecond: *value",
        "slug: [",
        "123: invalid",
    ],
)
def test_reject_unsafe_or_ambiguous_yaml(tmp_path: Path, body: str) -> None:
    target = tmp_path / "episode.yaml"
    target.write_text(body, encoding="utf-8")
    with pytest.raises(PublisherError):
        load_document(target)


def test_duplicate_json_keys(tmp_path: Path) -> None:
    path = tmp_path / "episode.json"
    path.write_text('{"slug":"first","slug":"second"}', encoding="utf-8")
    with pytest.raises(PublisherError):
        load_document(path)


def test_yaml_syntax_error_reports_line_without_source_excerpt(tmp_path: Path) -> None:
    path = tmp_path / "episode.yaml"
    path.write_text("titre: [valeur de test confidentielle\n", encoding="utf-8")
    with pytest.raises(PublisherError, match="YAML invalide.*ligne") as result:
        load_document(path)
    assert "valeur de test confidentielle" not in str(result.value)


def test_unknown_theme_and_invalid_storage_slug(source: Path, publisher: Publisher) -> None:
    mutate(source, theme_id="inconnu")
    with pytest.raises(PublisherError, match="Thème absent"):
        publisher.validate(source)
    mutate(source, theme_id="existence", slug="con")
    with pytest.raises(PublisherError, match="slug"):
        publisher.validate(source)


@pytest.mark.parametrize("filename", ["audio.wav", "cover.png", "episode.json"])
def test_missing_source(source: Path, publisher: Publisher, filename: str) -> None:
    (source / filename).unlink()
    with pytest.raises(PublisherError, match="exactement un"):
        validate_source(source, publisher.settings)


@pytest.mark.parametrize("extra", ["other.mp3", "other.webp", "episode.yaml"])
def test_ambiguous_source(source: Path, publisher: Publisher, extra: str) -> None:
    (source / extra).touch()
    with pytest.raises(PublisherError, match="exactement un"):
        validate_source(source, publisher.settings)


def test_media_and_metadata_limits(source: Path, publisher: Publisher) -> None:
    with (source / "cover.png").open("wb") as file:
        file.truncate(2 * 1024 * 1024)
    settings = publisher.settings.model_copy(update={"publisher_max_cover_mb": 1})
    with pytest.raises(PublisherError, match="1 Mio"):
        validate_source(source, settings)
    (source / "episode.json").write_bytes(b" " * (129 * 1024))
    with pytest.raises(PublisherError, match="volumineuses"):
        validate_source(source, settings)


def test_reparse_point_cannot_select_remote_source(
    source: Path,
    tmp_path: Path,
    publisher: Publisher,
) -> None:
    alias = tmp_path / "alias"
    if sys.platform == "win32":
        from _winapi import CreateJunction

        CreateJunction(str(source), str(alias))
    else:
        alias.symlink_to(source, target_is_directory=True)
    with pytest.raises(PublisherError, match="lien"):
        validate_source(alias, publisher.settings)


def test_directory_named_like_audio_is_not_a_source(source: Path, publisher: Publisher) -> None:
    audio = source / "audio.wav"
    audio.unlink()
    audio.mkdir()
    with pytest.raises(PublisherError, match="Type de fichier"):
        validate_source(source, publisher.settings)


def test_validation_decodes_a_private_snapshot(
    source: Path,
    publisher: Publisher,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    original = source / "audio.wav"
    decode = AudioProcessor.inspect
    paths: list[Path] = []

    def inspect(processor: AudioProcessor, path: Path) -> AudioAnalysis:
        assert path != original and path.read_bytes() == original.read_bytes()
        paths.append(path)
        return decode(processor, path)

    monkeypatch.setattr(AudioProcessor, "inspect", inspect)
    report = publisher.validate(source)
    assert report.source.audio == original
    assert len(paths) == 1 and not paths[0].exists()
    assert not publisher.storage.root.exists()


def test_source_changed_after_preliminary_size_check_is_revalidated(
    source: Path,
    publisher: Publisher,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    def validate_then_grow(folder: Path, settings: PublisherSettings) -> EpisodeSource:
        result = validate_source(folder, settings)
        with result.cover.open("ab") as cover:
            cover.truncate(2 * 1024 * 1024)
        return result

    settings = publisher.settings.model_copy(update={"publisher_max_cover_mb": 1})
    monkeypatch.setattr(pipeline, "validate_source", validate_then_grow)
    with pytest.raises(PublisherError, match="taille maximale"):
        Publisher(settings).validate(source)
