import re
from typing import Annotated

from fastapi import Header

ETagValidators = Annotated[
    list[str] | None, Header(alias="If-None-Match", description="ETags déjà en cache")
]
ETAG = re.compile(r'(?:^|,)[ \t]*(?P<tag>(?:W/)?"[^"\r\n]*")[ \t]*(?=,|$)')


def matches_etag(validators: list[str] | None, etag: str) -> bool:
    if validators is None:
        return False
    value = ",".join(validators).strip()
    return value == "*" or any(
        match["tag"].removeprefix("W/") == etag for match in ETAG.finditer(value)
    )
