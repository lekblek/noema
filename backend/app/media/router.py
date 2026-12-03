import re
from typing import Annotated

from fastapi import APIRouter, Header, Request, Response
from fastapi.responses import FileResponse
from starlette.datastructures import Headers
from starlette.types import Message, Receive, Scope, Send

from app.catalog.service import CatalogService
from app.core.errors import ErrorResponse, NoemaError, error_response
from app.core.http_cache import ETagValidators, matches_etag
from app.media.local_storage import LocalMediaStorage
from app.media.storage import MEDIA_TYPES, media_type

BINARY_CONTENT = {
    mime: {"schema": {"type": "string", "format": "binary"}}
    for mime in sorted(set(MEDIA_TYPES.values()))
}
FILE_HEADERS = {
    name: {"schema": {"type": "string"}}
    for name in ("Accept-Ranges", "Content-Length", "ETag", "Last-Modified", "Cache-Control")
}
REVALIDATION_HEADERS = ("Accept-Ranges", "ETag", "Last-Modified", "Cache-Control")
NOT_MODIFIED = {
    "description": "Média inchangé",
    "headers": {name: FILE_HEADERS[name] for name in REVALIDATION_HEADERS},
}
CONTENT_RANGE = {"schema": {"type": "string"}}
RANGE_UNIT = re.compile(r"[!#$%&'*+.^_`|~0-9A-Za-z-]+")


def has_unsupported_unit(header: str) -> bool:
    unit, separator, _ = header.partition("=")
    unit = unit.strip()
    return bool(separator and RANGE_UNIT.fullmatch(unit) and unit.lower() != "bytes")


class MediaFileResponse(FileResponse):
    """Keep Starlette's range handling and use Noema's error envelope for its rejections."""

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        rejected = False
        header = Headers(scope=scope).get("range")
        if header is not None and has_unsupported_unit(header):
            # HTTP requires ignoring an unknown unit. Starlette otherwise rejects it.
            scope = {
                **scope,
                "headers": [(key, value) for key, value in scope["headers"] if key != b"range"],
            }

        async def send_media(message: Message) -> None:
            nonlocal rejected
            if message["type"] == "http.response.start" and message["status"] in (400, 416):
                rejected = True
                headers = {"Accept-Ranges": "bytes"}
                for name, value in message["headers"]:
                    if name == b"content-range":
                        headers["Content-Range"] = value.decode("ascii")
                error = NoemaError(
                    "INVALID_RANGE",
                    message["status"],
                    "La plage demandée est invalide ou indisponible.",
                    headers,
                )
                await error_response(Request(scope), error)(scope, receive, send)
            elif not rejected:
                await send(message)

        await super().__call__(scope, receive, send_media)


def media_router(storage: LocalMediaStorage, catalog: CatalogService) -> APIRouter:
    router = APIRouter(tags=["médias locaux"])

    def representation(path: str) -> MediaFileResponse:
        not_found = NoemaError("MEDIA_NOT_FOUND", 404, "Le média demandé est introuvable.")
        try:
            media_type(path)
        except ValueError:
            raise not_found from None
        if not catalog.is_public_media(path) or (media := storage.find(path)) is None:
            raise not_found
        return MediaFileResponse(
            media.path,
            stat_result=media.stat,
            media_type=media.content_type,
            headers={"Cache-Control": "no-cache"},
        )

    def conditional(response: MediaFileResponse, validators: list[str] | None) -> Response | None:
        if not matches_etag(validators, response.headers["etag"]):
            return None
        return Response(
            status_code=304,
            headers={name: response.headers[name] for name in REVALIDATION_HEADERS},
        )

    @router.get(
        "/media/{path:path}",
        response_class=FileResponse,
        openapi_extra={
            "parameters": [
                {
                    "name": "If-Range",
                    "in": "header",
                    "schema": {"type": "string"},
                    "description": "ETag fort ou date de dernière modification du média en cache",
                }
            ]
        },
        responses={
            200: {
                "description": "Fichier complet",
                "content": BINARY_CONTENT,
                "headers": FILE_HEADERS,
            },
            206: {
                "description": "Fichier partiel",
                "content": {**BINARY_CONTENT, "multipart/byteranges": {}},
                "headers": {**FILE_HEADERS, "Content-Range": CONTENT_RANGE},
            },
            304: NOT_MODIFIED,
            400: {"model": ErrorResponse, "description": "Plage invalide"},
            404: {"model": ErrorResponse, "description": "Média introuvable"},
            416: {
                "model": ErrorResponse,
                "description": "Plage indisponible",
                "headers": {
                    "Content-Range": CONTENT_RANGE,
                    "Accept-Ranges": FILE_HEADERS["Accept-Ranges"],
                },
            },
            500: {"model": ErrorResponse, "description": "Erreur interne"},
            503: {"model": ErrorResponse, "description": "Catalogue indisponible"},
        },
    )
    def stream(
        path: str,
        validators: ETagValidators = None,
        range_header: Annotated[str | None, Header(alias="Range")] = None,
    ) -> Response:
        media = representation(path)
        if (cached := conditional(media, validators)) is not None:
            return cached
        if (
            range_header is not None
            and len(range_header) > 1024
            and not has_unsupported_unit(range_header)
        ):
            raise NoemaError(
                "INVALID_RANGE", 400, "La plage demandée est invalide.", {"Accept-Ranges": "bytes"}
            )
        return media

    @router.head(
        "/media/{path:path}",
        response_class=Response,
        responses={
            200: {"description": "Métadonnées du média", "headers": FILE_HEADERS},
            304: NOT_MODIFIED,
            404: {"description": "Média introuvable"},
            500: {"description": "Erreur interne"},
            503: {"description": "Catalogue indisponible"},
        },
    )
    def metadata(path: str, validators: ETagValidators = None) -> Response:
        media = representation(path)
        return conditional(media, validators) or Response(headers=media.headers)

    return router
