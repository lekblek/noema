from typing import Literal

from fastapi import APIRouter, Response
from pydantic import BaseModel

from app.catalog.repository import CatalogRepository
from app.core.errors import ErrorResponse


class LivenessResponse(BaseModel):
    status: Literal["ok"] = "ok"


class ReadinessResponse(BaseModel):
    status: Literal["ready"] = "ready"


def health_router(repository: CatalogRepository) -> APIRouter:
    router = APIRouter(prefix="/health", tags=["santé"])

    @router.get("/live")
    def live(response: Response) -> LivenessResponse:
        response.headers["Cache-Control"] = "no-store"
        return LivenessResponse()

    @router.get(
        "/ready", responses={503: {"model": ErrorResponse, "description": "Catalogue indisponible"}}
    )
    def ready(response: Response) -> ReadinessResponse:
        repository.read()
        response.headers["Cache-Control"] = "no-store"
        return ReadinessResponse()

    return router
