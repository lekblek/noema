import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

import pytest
from app.catalog.domain import CatalogSnapshot
from app.main import create_app
from click.testing import CliRunner
from fastapi.testclient import TestClient

from publisher import demo
from publisher.cli import main
from publisher.config import PublisherSettings
from publisher.demo import SEED
from publisher.demo import main as demo_main
from publisher.errors import PublisherError, terminal_text
from publisher.pipeline import Intent, Publisher
from tests.conftest import make_source


def state(root: Path) -> dict[Path, bytes]:
    return {path.relative_to(root): path.read_bytes() for path in root.rglob("*") if path.is_file()}


def env_for(settings: PublisherSettings) -> dict[str, str]:
    return dict(
        os.environ,
        NOEMA_ENV="test",
        LOCAL_CATALOG_PATH=str(settings.local_catalog_path),
        LOCAL_MEDIA_ROOT=str(settings.local_media_root),
        PUBLIC_MEDIA_BASE_URL="http://testserver/media",
        PUBLISHER_API_BASE_URL="http://testserver/v1",
        PUBLISHER_MEDIA_TIMEOUT_SECONDS="60",
        PYTHONUTF8="1",
    )


def test_cli_help_validation_dry_run_and_publish(
    publisher: Publisher,
    source: Path,
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    runner = CliRunner()
    scratch = tmp_path / "temporary"
    scratch.mkdir()
    monkeypatch.setattr(tempfile, "tempdir", str(scratch))
    help_result = runner.invoke(main, ["--help"])
    assert help_result.exit_code == 0
    assert all(command in help_result.output for command in ("validate", "publish", "seed-themes"))
    before = state(tmp_path)
    env = env_for(publisher.settings)
    validated = runner.invoke(main, ["validate", str(source)], env=env)
    assert validated.exit_code == 0, validated.output
    assert "Épisode valide" in validated.output
    simulated = runner.invoke(main, ["publish", str(source), "--dry-run"], env=env)
    assert simulated.exit_code == 0, simulated.output
    assert "Simulation réussie" in simulated.output
    assert state(tmp_path) == before and not list(scratch.iterdir())

    original = state(source)
    published = runner.invoke(main, ["publish", str(source)], env=env)
    assert published.exit_code == 0, published.output
    assert "Publication réussie" in published.output
    assert "http://testserver/v1/episodes/un-episode" in published.output
    assert not list(scratch.iterdir()) and state(source) == original

    duplicate = runner.invoke(main, ["publish", str(source)], env=env)
    assert duplicate.exit_code == 3
    assert "déjà utilisé" in duplicate.output


def test_api_visibility_begins_at_catalog_replacement(
    publisher: Publisher,
    source: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    write_catalog = publisher.repository.write
    with TestClient(create_app(publisher.settings)) as client:
        assert client.get("/v1/episodes").json()["total"] == 0

        def observe(snapshot: CatalogSnapshot) -> None:
            episode = snapshot.episodes[0]
            assert episode.audio_key is not None and episode.cover_key is not None
            assert publisher.storage.exists(episode.audio_key)
            assert publisher.storage.exists(episode.cover_key)
            assert client.get(f"/media/{episode.audio_key}").status_code == 404
            assert client.get(f"/media/{episode.cover_key}").status_code == 404
            assert client.get("/v1/episodes/un-episode").status_code == 404
            write_catalog(snapshot)

        monkeypatch.setattr(publisher.repository, "write", observe)
        result = publisher.publish(source)
        assert result.episode.duration_seconds == 12
        details = client.get("/v1/episodes/un-episode")
        assert details.status_code == 200
        docs = details.json()["episode"]
        audio = client.get(docs["audio_url"], headers={"Range": "bytes=0-1023"})
        cover = client.get(docs["cover_url"])
        assert audio.status_code == 206 and len(audio.content) == 1024
        assert audio.headers["content-range"].startswith("bytes 0-1023/")
        assert cover.status_code == 200 and cover.headers["content-type"] == "image/webp"


@pytest.mark.parametrize("point", ["cover", "catalogue"])
def test_rollback_keeps_existing_media_and_catalog(
    point: str,
    publisher: Publisher,
    source: Path,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    publisher.publish(source)
    baseline_catalog = publisher.repository.path.read_bytes()
    baseline_media = state(publisher.storage.root)
    other = make_source(tmp_path / "other", slug="autre-episode")
    real_put = publisher.storage.put_object

    def fail_second(key: str, source_file: Path, mime: str) -> str:
        if mime == "image/webp":
            raise OSError("échec simulé de la couverture")
        return real_put(key, source_file, mime)

    def fail_write(_catalog: CatalogSnapshot) -> None:
        raise RuntimeError("échec simulé du catalogue")

    if point == "cover":
        monkeypatch.setattr(publisher.storage, "put_object", fail_second)
    else:
        monkeypatch.setattr(publisher.repository, "write", fail_write)
    with pytest.raises(PublisherError, match="réconciliés") as failure:
        publisher.publish(other)
    assert failure.value.exit_code == 5
    assert publisher.repository.path.read_bytes() == baseline_catalog
    assert state(publisher.storage.root) == baseline_media
    assert not list(publisher.journals.glob("*.json"))


def test_resume_uncommitted_and_committed_journals(publisher: Publisher, source: Path) -> None:
    result = publisher.publish(source)
    episode = result.episode
    assert episode.audio_key is not None
    audio = publisher.storage.root / episode.audio_key
    committed = Intent(
        token=episode.audio_key.split("/")[2][1:],
        slug=episode.slug,
        media_root=str(publisher.storage.root),
    )
    abandoned = Intent(
        token="a" * 32,
        slug="interrompu",
        media_root=str(publisher.storage.root),
    )
    before = state(publisher.storage.root)
    for record in (committed, abandoned):
        journal = publisher.journals / f"{record.token}.json"
        journal.write_text(record.model_dump_json(), encoding="utf-8")
    orphan = publisher.storage.root / abandoned.keys[0]
    orphan.parent.mkdir(parents=True)
    orphan.write_bytes(b"copie partielle")
    publisher.seed_themes(SEED / "themes.yaml")
    assert not orphan.exists()
    assert not list(publisher.journals.glob("*.json"))
    assert audio.exists() and state(publisher.storage.root) == before


def test_seed_idempotence_and_preservation_of_referenced_themes(
    publisher: Publisher,
    source: Path,
    tmp_path: Path,
) -> None:
    publisher.publish(source)
    before = publisher.repository.path.read_bytes()
    assert publisher.seed_themes(SEED / "themes.yaml") == (4, 1, False)
    assert publisher.repository.path.read_bytes() == before

    partial = tmp_path / "partial.yaml"
    partial.write_text(
        "themes: []\nquotes:\n  - id: citation-de-test\n    text: Une phrase.\n"
        "    attribution: Noema\n    is_active: true\n",
        encoding="utf-8",
    )
    assert publisher.seed_themes(partial) == (4, 2, True)
    assert publisher.seed_themes(partial) == (4, 2, False)
    snapshot = publisher.repository.read()
    assert [quote.id for quote in snapshot.quotes if quote.is_active] == ["citation-de-test"]
    assert snapshot.episodes[0].theme_id == "existence"


def test_post_replace_error_is_reported_as_a_visible_publication(
    publisher: Publisher,
    source: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    write = publisher.repository.write

    def fail_after_replace(catalog: CatalogSnapshot) -> None:
        write(catalog)
        raise OSError("nettoyage après remplacement simulé")

    monkeypatch.setattr(publisher.repository, "write", fail_after_replace)
    report = publisher.publish(source)
    assert publisher.repository.read().episodes == (report.episode,)
    assert len(state(publisher.storage.root)) == 2
    assert not list(publisher.journals.glob("*.json"))


def test_seed_reports_visible_changes_after_a_post_replace_error(
    publisher: Publisher,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    partial = tmp_path / "partial.yaml"
    partial.write_text(
        "themes: []\nquotes:\n  - id: citation-de-test\n    text: Une phrase.\n"
        "    attribution: Noema\n",
        encoding="utf-8",
    )
    write = publisher.repository.write

    def fail_after_replace(catalog: CatalogSnapshot) -> None:
        write(catalog)
        raise OSError("nettoyage après remplacement simulé")

    monkeypatch.setattr(publisher.repository, "write", fail_after_replace)
    assert publisher.seed_themes(partial) == (4, 2, True)
    assert publisher.seed_themes(partial) == (4, 2, False)


def test_cli_does_not_repeat_rejected_editorial_values(
    publisher: Publisher,
    source: Path,
) -> None:
    metadata = source / "episode.json"
    fields: dict[str, object] = json.loads(metadata.read_text(encoding="utf-8"))
    fields["title"] = "Valeur éditoriale de test " * 100
    metadata.write_text(json.dumps(fields, ensure_ascii=False), encoding="utf-8")
    result = CliRunner().invoke(main, ["validate", str(source)], env=env_for(publisher.settings))
    assert result.exit_code == 2
    assert "title" in result.output and "Valeur éditoriale de test" not in result.output


def test_demo_reports_bad_configuration_without_creating_output(tmp_path: Path) -> None:
    output = tmp_path / "demo"
    result = CliRunner().invoke(
        demo_main,
        ["--output", str(output)],
        env={"PUBLISHER_MEDIA_TIMEOUT_SECONDS": "valeur-confidentielle-de-test"},
    )
    assert result.exit_code == 1
    assert "publisher_media_timeout_seconds" in result.output
    assert "valeur-confidentielle-de-test" not in result.output
    assert not output.exists()


def test_demo_requires_local_seed_before_creating_output(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(demo, "SEED", tmp_path / "unavailable")
    output = tmp_path / "demo"
    result = CliRunner().invoke(demo_main, ["--output", str(output)])
    assert result.exit_code == 1
    assert "Sources de démonstration introuvables" in result.output
    assert not output.exists()


def test_terminal_filters_control_characters_and_preserves_french_text() -> None:
    assert terminal_text("Épisode\rprovisoire\u0001") == "Épisode provisoire�"
    assert terminal_text("ligne 1\nligne 2", multiline=True) == "ligne 1\nligne 2"


def test_conflicting_featured_episode_rejected(
    publisher: Publisher,
    tmp_path: Path,
) -> None:
    first = make_source(tmp_path / "first", slug="premier", featured=True)
    second = make_source(tmp_path / "second", slug="second", featured=True)
    publisher.publish(first)
    with pytest.raises(PublisherError, match="déjà un épisode publié mis en avant"):
        publisher.publish(second)
    assert len(publisher.repository.read().episodes) == 1


@pytest.mark.parametrize("duplicate", [False, True])
def test_two_cli_processes_share_the_catalog_lock(
    duplicate: bool,
    publisher: Publisher,
    source: Path,
    tmp_path: Path,
) -> None:
    other = make_source(tmp_path / "other", slug="un-episode" if duplicate else "autre-episode")
    env = env_for(publisher.settings)
    command = [sys.executable, "-m", "publisher.cli", "publish"]
    # Both processes use the current project interpreter and trusted fixture directories.
    with (
        subprocess.Popen(  # noqa: S603
            [*command, str(source)],
            env=env,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            encoding="utf-8",
            shell=False,
        ) as first,
        subprocess.Popen(  # noqa: S603
            [*command, str(other)],
            env=env,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            encoding="utf-8",
            shell=False,
        ) as second,
    ):
        first_output, _ = first.communicate(timeout=90)
        second_output, _ = second.communicate(timeout=90)
    assert sorted((first.returncode, second.returncode)) == ([0, 3] if duplicate else [0, 0]), (
        first_output,
        second_output,
    )
    assert len(publisher.repository.read().episodes) == (1 if duplicate else 2)
    assert len(state(publisher.storage.root)) == (2 if duplicate else 4)


def test_storage_refuses_to_replace_existing_object(
    publisher: Publisher,
    source: Path,
) -> None:
    result = publisher.publish(source)
    audio = result.episode.audio_key
    assert audio is not None
    file = publisher.storage.root / audio
    old = file.read_bytes()
    with pytest.raises(FileExistsError):
        publisher.storage.put_object(audio, file, "audio/mp4")
    assert file.read_bytes() == old


def test_catalog_corruption_prevents_writes(
    publisher: Publisher,
    source: Path,
) -> None:
    publisher.repository.path.write_text("{", encoding="utf-8")
    result = CliRunner().invoke(main, ["publish", str(source)], env=env_for(publisher.settings))
    assert result.exit_code == 3
    assert "catalogue" in result.output
    assert not publisher.storage.root.exists()


def test_bad_seed_rejects_catalog_inconsistencies(publisher: Publisher, tmp_path: Path) -> None:
    path = tmp_path / "duplicate.json"
    theme = publisher.repository.read().themes[0].model_dump(mode="json")
    path.write_text(json.dumps({"themes": [theme, theme]}), encoding="utf-8")
    before = publisher.repository.path.read_bytes()
    response = CliRunner().invoke(main, ["seed-themes", str(path)], env=env_for(publisher.settings))
    assert response.exit_code == 2
    assert publisher.repository.path.read_bytes() == before
