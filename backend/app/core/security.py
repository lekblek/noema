import logging
import re
from collections import deque
from math import ceil
from time import monotonic
from uuid import uuid4

from fastapi import Request, Response
from fastapi.routing import APIRoute
from starlette.middleware.base import RequestResponseEndpoint

from app.core.errors import NoemaError, error_response

REQUEST_ID = re.compile(r"[A-Za-z0-9][A-Za-z0-9_-]{0,63}")
logger = logging.getLogger("noema.http")


class CatalogRateLimit:
    """A per-process budget for catalog reads without collecting client identifiers."""

    def __init__(self, limit: int) -> None:
        self.limit = limit
        self._requests: deque[float] = deque()

    def check(self, now: float) -> None:
        while self._requests and self._requests[0] <= now - 60:
            self._requests.popleft()
        if len(self._requests) >= self.limit:
            retry_after = ceil(self._requests[0] + 60 - now)
            raise NoemaError(
                "RATE_LIMITED",
                429,
                "Veuillez patienter avant de réessayer.",
                {"Retry-After": str(retry_after)},
            )
        self._requests.append(now)


async def protect_requests(
    request: Request, call_next: RequestResponseEndpoint, rate_limit: CatalogRateLimit
) -> Response:
    try:
        root = request.scope.get("root_path", "").rstrip("/")
        path = request.scope["path"]
        if root and path.startswith(root + "/"):
            path = path[len(root) :]
        if request.method == "GET" and path.startswith("/v1/"):
            rate_limit.check(monotonic())
        return await call_next(request)
    except NoemaError as error:
        return error_response(request, error)
    except Exception:
        logger.exception("Erreur interne", extra={"request_id": request.state.request_id})
        return error_response(
            request, NoemaError("INTERNAL_ERROR", 500, "Une erreur interne est survenue.")
        )


async def request_context(request: Request, call_next: RequestResponseEndpoint) -> Response:
    started = monotonic()
    incoming = request.headers.get("X-Request-ID", "")
    request_id = incoming if REQUEST_ID.fullmatch(incoming) else f"req_{uuid4().hex}"
    request.state.request_id = request_id
    response = await call_next(request)
    if (
        response.status_code == 400
        and request.method == "OPTIONS"
        and "origin" in request.headers
        and "access-control-request-method" in request.headers
    ):
        cors_headers = {
            key: value
            for key, value in response.headers.items()
            if key.startswith("access-control-") or key == "vary"
        }
        response = error_response(
            request,
            NoemaError("CORS_REJECTED", 400, "Cette requête CORS est refusée.", cors_headers),
        )
    response.headers["X-Request-ID"] = request_id
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["Referrer-Policy"] = "no-referrer"
    if response.headers.get("content-type") == "application/json":
        response.headers["Content-Type"] = "application/json; charset=utf-8"

    route = request.scope.get("route")
    logger.info(
        "Requête HTTP",
        extra={
            "request_id": request_id,
            "method": request.method,
            "path": route.path if isinstance(route, APIRoute) else "-",
            "status_code": response.status_code,
            "duration_ms": round((monotonic() - started) * 1000, 2),
        },
    )
    return response
