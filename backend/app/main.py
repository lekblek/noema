from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request, Response
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException
from starlette.middleware.base import RequestResponseEndpoint
from starlette.middleware.cors import CORSMiddleware

from app.catalog.local_repo import LocalJsonCatalogRepository
from app.catalog.router import catalog_router
from app.catalog.service import CatalogService
from app.core.config import Settings
from app.core.docs import add_local_docs
from app.core.errors import (
    NoemaError,
    handle_http_error,
    handle_noema_error,
    handle_validation_error,
)
from app.core.logging import configure_logging
from app.core.security import CatalogRateLimit, protect_requests, request_context
from app.health.router import health_router
from app.media.local_storage import LocalMediaStorage
from app.media.router import media_router


def create_app(settings: Settings | None = None) -> FastAPI:
    settings = settings or Settings()
    repository = LocalJsonCatalogRepository(settings.local_catalog_path)
    storage = LocalMediaStorage(settings.local_media_root, settings.public_media_base_url)
    catalog = CatalogService(repository, storage)
    rate_limit = CatalogRateLimit(settings.catalog_requests_per_minute)
    local = settings.noema_env in ("local", "test")
    log_format = settings.noema_log_format or ("pretty" if local else "json")

    @asynccontextmanager
    async def lifespan(_app: FastAPI) -> AsyncGenerator[None, None]:
        configure_logging(settings.noema_log_level, log_format)
        yield

    app = FastAPI(
        title=settings.noema_app_name,
        version=settings.noema_api_version,
        debug=False,
        docs_url=None,
        openapi_url="/openapi.json" if local else None,
        redoc_url=None,
        swagger_ui_oauth2_redirect_url=None,
        lifespan=lifespan,
        redirect_slashes=False,
    )

    @app.middleware("http")
    async def protected(request: Request, call_next: RequestResponseEndpoint) -> Response:
        return await protect_requests(request, call_next, rate_limit)

    if settings.cors_allowed_origins:
        app.add_middleware(
            CORSMiddleware,
            allow_origins=settings.cors_allowed_origins,
            allow_methods=["GET", "HEAD"],
            allow_headers=["Range", "If-Range", "If-None-Match", "X-Request-ID"],
            expose_headers=[
                "X-Request-ID",
                "ETag",
                "Accept-Ranges",
                "Content-Range",
                "Retry-After",
            ],
        )

    @app.middleware("http")
    async def http_context(request: Request, call_next: RequestResponseEndpoint) -> Response:
        return await request_context(request, call_next)

    app.add_exception_handler(NoemaError, handle_noema_error)
    app.add_exception_handler(RequestValidationError, handle_validation_error)
    app.add_exception_handler(HTTPException, handle_http_error)
    app.include_router(health_router(repository))
    app.include_router(catalog_router(catalog))
    if local:
        add_local_docs(app)
        app.include_router(media_router(storage, catalog))
    return app
