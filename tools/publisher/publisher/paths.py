import os
import stat
from collections.abc import Generator
from contextlib import contextmanager
from pathlib import Path
from typing import BinaryIO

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


@contextmanager
def verified_source(path: Path) -> Generator[BinaryIO]:
    checked = plain_path(path)
    expected = checked.lstat()

    def open_source(name: str, flags: int) -> int:
        return os.open(name, flags | getattr(os, "O_NOFOLLOW", 0) | getattr(os, "O_NONBLOCK", 0))

    with open(checked, "rb", opener=open_source) as source:
        started = os.fstat(source.fileno())
        if not stat.S_ISREG(started.st_mode) or not os.path.samestat(expected, started):
            raise PublisherError(f"Source remplacée pendant la lecture : {path.name}.")
        yield source
        finished = os.fstat(source.fileno())
        if (finished.st_size, finished.st_mtime_ns) != (started.st_size, started.st_mtime_ns):
            raise PublisherError(f"Source modifiée pendant la lecture : {path.name}.")


def snapshot_file(path: Path, target: Path, limit: int) -> Path:
    remaining = limit
    with verified_source(path) as source:
        size = os.fstat(source.fileno()).st_size
        if not 0 < size <= limit:
            raise PublisherError(f"{path.name} est vide ou a dépassé la taille maximale.")
        with target.open("xb") as output:
            while block := source.read(1024 * 1024):
                remaining -= len(block)
                if remaining < 0:
                    raise PublisherError(f"{path.name} a dépassé la taille maximale.")
                output.write(block)
        if limit - remaining != size:
            raise PublisherError(f"Source modifiée pendant la lecture : {path.name}.")
    return target
