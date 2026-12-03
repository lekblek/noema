from hashlib import sha256
from typing import Annotated

from fastapi import APIRouter, Header, Path, Query, Response
from pydantic import BaseModel

from app.catalog.domain import Slug
from app.catalog.schemas import (
    DEFAULT_LIMIT,
    MAX_QUERY_LENGTH,
    EpisodeDetailResponse,
    EpisodeListResponse,
    Offset,
    PageSize,
    SanctuaryResponse,
    SearchResponse,
    ThemeListResponse,
)
from app.catalog.service import CatalogService
from app.core.errors import ErrorResponse

Validators = Annotated[
    list[str] | None, Header(alias="If-None-Match", description="ETag du catalogue déjà en cache")
]
CACHE_HEADERS = {
    header: {"schema": {"type": "string"}} for header in ("Cache-Control", "ETag", "X-Request-ID")
}
CACHED_RESPONSES: dict[int | str, dict[str, object]] = {
    200: {"description": "Catalogue", "headers": CACHE_HEADERS},
    304: {"description": "Catalogue inchangé", "headers": CACHE_HEADERS},
    429: {"model": ErrorResponse, "description": "Quota local atteint"},
    500: {"model": ErrorResponse, "description": "Erreur interne"},
    503: {"model": ErrorResponse, "description": "Catalogue indisponible"},
}


def cached_json(validators: list[str] | None, model: BaseModel) -> Response:
    body = model.model_dump_json().encode("utf-8")
    etag = f'"{sha256(body).hexdigest()}"'
    headers = {"Cache-Control": "public, max-age=60", "ETag": etag}
    if validators and (
        (len(validators) == 1 and validators[0].strip() == "*")
        or any(
            tag.strip().removeprefix("W/") == etag
            for value in validators
            for tag in value.split(",")
        )
    ):
        return Response(status_code=304, headers=headers)
    return Response(content=body, media_type="application/json", headers=headers)


def catalog_router(service: CatalogService) -> APIRouter:
    router = APIRouter(prefix="/v1", tags=["catalogue"], responses=CACHED_RESPONSES)
    validation: dict[int | str, dict[str, object]] = {
        422: {"model": ErrorResponse, "description": "Paramètres invalides"}
    }

    @router.get("/sanctuary", response_model=SanctuaryResponse)
    def sanctuary(validators: Validators = None) -> Response:
        return cached_json(validators, service.sanctuary())

    @router.get("/episodes", response_model=EpisodeListResponse, responses=validation)
    def episodes(
        theme: Annotated[Slug | None, Query()] = None,
        limit: Annotated[PageSize, Query()] = DEFAULT_LIMIT,
        offset: Annotated[Offset, Query()] = 0,
        validators: Validators = None,
    ) -> Response:
        return cached_json(validators, service.list_episodes(theme, limit, offset))

    @router.get(
        "/episodes/{slug}",
        response_model=EpisodeDetailResponse,
        responses={
            **validation,
            404: {"model": ErrorResponse, "description": "Épisode introuvable"},
        },
    )
    def episode_detail(slug: Annotated[Slug, Path()], validators: Validators = None) -> Response:
        return cached_json(validators, service.detail(slug))

    @router.get("/themes", response_model=ThemeListResponse)
    def themes(validators: Validators = None) -> Response:
        return cached_json(validators, service.themes())

    @router.get("/search", response_model=SearchResponse, responses=validation)
    def search(
        q: Annotated[str, Query(min_length=1, max_length=MAX_QUERY_LENGTH)],
        limit: Annotated[PageSize, Query()] = DEFAULT_LIMIT,
        validators: Validators = None,
    ) -> Response:
        return cached_json(validators, service.search(q, limit))

    return router
