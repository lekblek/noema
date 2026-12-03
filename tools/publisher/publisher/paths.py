import os
import stat
from pathlib import Path

from publisher.errors import PublisherError


def plain_path(path: Path, *, directory: bool = False) -> Path:
    absolute = Path(os.path.abspath(path))
    try:
        info = absolute.lstat()
        attributes: int = getattr(info, "st_file_attributes", 0)
        expected = stat.S_ISDIR if directory else stat.S_ISREG
        if (
            not expected(info.st_mode)
            or attributes & stat.FILE_ATTRIBUTE_REPARSE_POINT
            or absolute.resolve(strict=True) != absolute
        ):
            raise PublisherError(f"Type de fichier ou lien interdit : {absolute.name}")
    except (OSError, RuntimeError) as error:
        raise PublisherError(f"Chemin inaccessible : {absolute.name}") from error
    return absolute


def snapshot_file(path: Path, target: Path, limit: int) -> Path:
    remaining = limit
    with plain_path(path).open("rb") as source, target.open("xb") as output:
        while block := source.read(1024 * 1024):
            remaining -= len(block)
            if remaining < 0:
                raise PublisherError(f"{path.name} a dépassé la taille maximale.")
            output.write(block)
    return target
