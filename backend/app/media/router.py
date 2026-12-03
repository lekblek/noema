from typing import Annotated

from fastapi import APIRouter, Header, Request
from fastapi.responses import FileResponse
from starlette.types import Message, Receive, Scope, Send

from app.catalog.service import CatalogService
from app.core.errors import ErrorResponse, NoemaError, error_response
from app.media.local_storage import LocalMediaStorage
from app.media.storage import MEDIA_TYPES, media_type

BINARY_CONTENT = {
    mime: {"schema": {"type": "string", "format": "binary"}}
    for mime in sorted(set(MEDIA_TYPES.values()))
}
FILE_HEADERS = {
    name: {"schema": {"type": "string"}}
    for name in ("Accept-Ranges", "Content-Length", "ETag", "Cache-Control")
}


class MediaFileResponse(FileResponse):
    """Keep Starlette's range handling and use Noema's error envelope for its rejections."""

    async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None:
        rejected = False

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

    @router.get(
        "/media/{path:path}",
        response_class=FileResponse,
        responses={
            200: {
                "description": "Fichier complet",
                "content": BINARY_CONTENT,
                "headers": FILE_HEADERS,
            },
            206: {
                "description": "Fichier partiel",
                "content": {**BINARY_CONTENT, "multipart/byteranges": {}},
                "headers": {**FILE_HEADERS, "Content-Range": {"schema": {"type": "string"}}},
            },
            400: {"model": ErrorResponse, "description": "Plage invalide"},
            404: {"model": ErrorResponse, "description": "Média introuvable"},
            416: {
                "model": ErrorResponse,
                "description": "Plage indisponible",
                "headers": {"Content-Range": {"schema": {"type": "string"}}},
            },
            503: {"model": ErrorResponse, "description": "Catalogue indisponible"},
        },
    )
    @router.head("/media/{path:path}", response_class=FileResponse, include_in_schema=False)
    def stream(
        path: str, range_header: Annotated[str | None, Header(alias="Range")] = None
    ) -> FileResponse:
        not_found = NoemaError("MEDIA_NOT_FOUND", 404, "Le média demandé est introuvable.")
        try:
            media_type(path)
        except ValueError:
            raise not_found from None
        if not catalog.is_public_media(path) or (media := storage.find(path)) is None:
            raise not_found
        if range_header is not None and len(range_header) > 1024:
            raise NoemaError(
                "INVALID_RANGE", 400, "La plage demandée est invalide.", {"Accept-Ranges": "bytes"}
            )
        return MediaFileResponse(
            media.path,
            stat_result=media.stat,
            media_type=media.content_type,
            headers={"Cache-Control": "no-cache"},
        )

    return router
