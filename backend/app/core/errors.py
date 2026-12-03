from collections.abc import Mapping

from fastapi import Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from starlette.exceptions import HTTPException


class ErrorDetail(BaseModel):
    code: str
    message: str
    request_id: str


class ErrorResponse(BaseModel):
    error: ErrorDetail


class NoemaError(Exception):
    def __init__(
        self,
        code: str,
        status_code: int,
        message: str,
        headers: Mapping[str, str] | None = None,
    ) -> None:
        super().__init__(message)
        self.code = code
        self.status_code = status_code
        self.message = message
        self.headers = headers


class CatalogUnavailable(NoemaError):
    def __init__(self) -> None:
        super().__init__("CATALOG_UNAVAILABLE", 503, "Le catalogue est momentanément indisponible.")


def error_response(request: Request, error: NoemaError) -> JSONResponse:
    request_id: str = request.state.request_id
    payload = ErrorResponse(
        error=ErrorDetail(code=error.code, message=error.message, request_id=request_id)
    )
    headers = dict(error.headers or {})
    headers["Cache-Control"] = "no-store"
    return JSONResponse(payload.model_dump(), status_code=error.status_code, headers=headers)


async def handle_noema_error(request: Request, error: Exception) -> JSONResponse:
    if not isinstance(error, NoemaError):
        raise error
    return error_response(request, error)


async def handle_validation_error(request: Request, _error: Exception) -> JSONResponse:
    return error_response(
        request, NoemaError("VALIDATION_ERROR", 422, "Les paramètres de la requête sont invalides.")
    )


async def handle_http_error(request: Request, error: Exception) -> JSONResponse:
    if not isinstance(error, HTTPException):
        raise error
    code, message = {
        404: ("NOT_FOUND", "La ressource demandée est introuvable."),
        405: ("METHOD_NOT_ALLOWED", "Cette méthode HTTP est indisponible."),
    }.get(error.status_code, ("HTTP_ERROR", "La requête n'a pas pu être traitée."))
    return error_response(request, NoemaError(code, error.status_code, message, error.headers))
