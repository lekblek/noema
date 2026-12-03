import json
from collections.abc import Hashable
from dataclasses import dataclass
from datetime import date, datetime
from pathlib import Path
from typing import Self

import yaml
from app.catalog.domain import CatalogSnapshot, EpisodeEditorial, Theme
from pydantic import ValidationError, model_validator
from yaml.error import MarkedYAMLError
from yaml.events import AliasEvent
from yaml.nodes import Node, ScalarNode

from publisher.config import PublisherSettings
from publisher.errors import PublisherError, validation_message
from publisher.paths import plain_path, verified_source

AUDIO_EXTENSIONS = frozenset({".wav", ".flac", ".mp3", ".m4a", ".aac"})
COVER_EXTENSIONS = frozenset({".jpg", ".jpeg", ".png", ".webp"})
METADATA_LIMIT = 128 * 1024
MIB = 1024 * 1024


class MetadataLoader(yaml.SafeLoader):
    def construct_mapping(self, node: Node, deep: bool = False) -> dict[Hashable, object]:
        if not isinstance(node, yaml.MappingNode):
            raise ValueError("Une table YAML est attendue.")
        keys: set[str] = set()
        for key, _ in node.value:
            if (
                not isinstance(key, ScalarNode)
                or key.tag != "tag:yaml.org,2002:str"
                or key.value in keys
            ):
                raise PublisherError("Les clés YAML doivent être textuelles et uniques.")
            keys.add(key.value)
        return super().construct_mapping(node, deep=deep)


def unique_object(pairs: list[tuple[str, object]]) -> dict[str, object]:
    values = dict(pairs)
    if len(values) != len(pairs):
        raise PublisherError("Les clés JSON doivent être uniques.")
    return values


def encode_date(value: object) -> str:
    if isinstance(value, (datetime, date)):
        return value.isoformat()
    raise TypeError("Type de métadonnée non pris en charge.")


def load_document(path: Path) -> str:
    try:
        with verified_source(path) as stream:
            data = stream.read(METADATA_LIMIT + 1)
        if len(data) > METADATA_LIMIT:
            raise PublisherError(f"Métadonnées trop volumineuses : {path.name}")
        if path.suffix.lower() in {".yaml", ".yml"}:
            content = data.decode("utf-8-sig")
            if any(
                isinstance(event, AliasEvent)
                for event in yaml.parse(content, Loader=yaml.SafeLoader)
            ):
                raise PublisherError("Les alias YAML sont interdits.")
            loader = MetadataLoader(content)
            try:
                document: object = loader.get_single_data()
            finally:
                loader.dispose()
        elif path.suffix.lower() == ".json":
            document = json.loads(data.decode("utf-8-sig"), object_pairs_hook=unique_object)
        else:
            raise PublisherError("Utiliser un document YAML ou JSON.")
        return json.dumps(document, ensure_ascii=False, allow_nan=False, default=encode_date)
    except json.JSONDecodeError as error:
        raise PublisherError(f"JSON invalide dans {path.name}, ligne {error.lineno}.") from error
    except MarkedYAMLError as error:
        mark = error.problem_mark
        position = f", ligne {mark.line + 1}" if mark is not None else ""
        raise PublisherError(f"YAML invalide dans {path.name}{position}.") from error
    except (OSError, ValueError, TypeError, RecursionError, yaml.YAMLError) as error:
        raise PublisherError(f"Document illisible ou ambigu : {path.name}.") from error


class EpisodeInput(EpisodeEditorial):
    @model_validator(mode="after")
    def require_editorial_fields(self) -> Self:
        optional_in_drafts = {"concepts", "questions", "cover_alt", "published_at", "is_featured"}
        missing = optional_in_drafts - self.model_fields_set
        if self.cover_alt is None:
            missing.add("cover_alt")
        if self.published_at is None:
            missing.add("published_at")
        if missing:
            raise ValueError(f"Champs éditoriaux requis : {', '.join(sorted(missing))}.")
        return self


@dataclass(frozen=True)
class EpisodeSource:
    editorial: EpisodeInput
    audio: Path
    cover: Path


def choose_one(files: list[Path], label: str) -> Path:
    if len(files) != 1:
        raise PublisherError(f"Le dossier doit contenir exactement un fichier {label}.")
    return plain_path(files[0])


def limited_file(files: list[Path], label: str, max_mb: int) -> Path:
    path = choose_one(files, label)
    size = path.stat().st_size
    if size == 0 or size > max_mb * MIB:
        raise PublisherError(f"{label.capitalize()} vide ou supérieur à {max_mb} Mio.")
    return path


def validate_source(folder: Path, settings: PublisherSettings) -> EpisodeSource:
    directory = plain_path(folder, directory=True)
    entries = list(directory.iterdir())
    metadata = choose_one(
        [path for path in entries if path.name.lower() in {"episode.yaml", "episode.json"}],
        "episode.yaml ou episode.json",
    )
    try:
        editorial = EpisodeInput.model_validate_json(load_document(metadata))
    except ValidationError as error:
        raise PublisherError(validation_message(error)) from error
    return EpisodeSource(
        editorial=editorial,
        audio=limited_file(
            [path for path in entries if path.suffix.lower() in AUDIO_EXTENSIONS],
            "audio",
            settings.publisher_max_audio_mb,
        ),
        cover=limited_file(
            [path for path in entries if path.suffix.lower() in COVER_EXTENSIONS],
            "couverture",
            settings.publisher_max_cover_mb,
        ),
    )


def validate_catalog(episode: EpisodeInput, catalog: CatalogSnapshot) -> Theme:
    if any(item.slug == episode.slug or item.id == episode.slug for item in catalog.episodes):
        raise PublisherError(f"Identifiant ou slug déjà utilisé : {episode.slug}.", 3)
    if episode.is_featured and any(
        item.is_featured and item.status == "published" for item in catalog.episodes
    ):
        raise PublisherError("Le catalogue possède déjà un épisode publié mis en avant.", 3)
    theme = next((theme for theme in catalog.themes if theme.id == episode.theme_id), None)
    if theme is None:
        raise PublisherError(f"Thème absent : {episode.theme_id}.", 3)
    return theme
