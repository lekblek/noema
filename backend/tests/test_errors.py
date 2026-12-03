import json
from collections.abc import Mapping

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient

from app.core.config import Settings
from app.core.errors import NoemaError
from app.core.security import CatalogRateLimit
from app.main import create_app
from tests.settings import IsolatedSettings


def test_validation_envelope_discards_input(client: TestClient) -> None:
    response = client.get(
        "/v1/search",
        params={"q": "privé", "limit": "secret-local"},
        headers={"X-Request-ID": "test_request-15"},
    )
    assert response.status_code == 422
    assert response.headers["X-Request-ID"] == "test_request-15"
    assert response.headers["Cache-Control"] == "no-store"
    assert response.headers["X-Content-Type-Options"] == "nosniff"
    assert response.headers["X-Frame-Options"] == "DENY"
    assert response.headers["Content-Type"] == "application/json; charset=utf-8"
    assert response.json() == {
        "error": {
            "code": "VALIDATION_ERROR",
            "message": "Les paramètres de la requête sont invalides.",
            "request_id": "test_request-15",
        }
    }
    assert "secret-local" not in response.text


def test_internal_error_is_generic_and_logs_correlate(
    settings: Settings, capsys: pytest.CaptureFixture[str]
) -> None:
    app = create_app(
        IsolatedSettings(
            noema_env="test",
            noema_log_level="INFO",
            noema_log_format="json",
            local_catalog_path=settings.local_catalog_path,
            local_media_root=settings.local_media_root,
            cors_allowed_origins=("https://editor.example",),
        )
    )

    @app.get("/unexpected")
    def unexpected() -> None:
        raise RuntimeError("private value in an unexpected exception")

    with TestClient(app) as client:
        response = client.get(
            "/unexpected",
            headers={
                "X-Request-ID": "broken id",
                "Origin": "https://editor.example",
            },
        )

    assert response.status_code == 500
    assert response.headers["access-control-allow-origin"] == "https://editor.example"
    request_id = response.headers["X-Request-ID"]
    assert request_id.startswith("req_")
    assert response.json() == {
        "error": {
            "code": "INTERNAL_ERROR",
            "message": "Une erreur interne est survenue.",
            "request_id": request_id,
        }
    }
    output = capsys.readouterr().out
    assert "private value" not in output
    records: list[Mapping[str, object]] = [json.loads(line) for line in output.splitlines()]
    assert any(
        record.get("exception_type") == "RuntimeError"
        and record.get("traceback")
        and record["request_id"] == request_id
        for record in records
    )
    assert any(
        record.get("status_code") == 500
        and record.get("path") == "/unexpected"
        and record["request_id"] == request_id
        for record in records
    )


def test_methods_http_errors_and_no_public_writes(client: TestClient) -> None:
    failure = client.post("/v1/episodes", json={"title": "Test"})
    assert failure.status_code == 405
    assert failure.json()["error"]["code"] == "METHOD_NOT_ALLOWED"
    assert failure.headers["Allow"] == "GET"
    assert client.get("/missing-route").json()["error"]["code"] == "NOT_FOUND"


def test_explicit_cors_origins_and_read_methods(settings: Settings) -> None:
    settings = settings.model_copy(update={"cors_allowed_origins": ("https://editor.example",)})
    with TestClient(create_app(settings)) as client:
        allowed = client.options(
            "/v1/themes",
            headers={
                "Origin": "https://editor.example",
                "Access-Control-Request-Method": "GET",
                "Access-Control-Request-Headers": "If-None-Match",
            },
        )
        assert allowed.status_code == 200
        assert allowed.headers["access-control-allow-origin"] == "https://editor.example"
        assert "POST" not in allowed.headers["access-control-allow-methods"]
        assert "access-control-allow-credentials" not in allowed.headers
        assert "x-request-id" in allowed.headers

        denied = client.options(
            "/v1/themes",
            headers={
                "Origin": "https://editor.example",
                "Access-Control-Request-Method": "POST",
            },
        )
        assert denied.status_code == 400
        assert denied.json()["error"]["code"] == "CORS_REJECTED"

        denied = client.get("/v1/themes", headers={"Origin": "https://foreign.example"})
        assert "access-control-allow-origin" not in denied.headers


def test_catalog_rate_limit_and_expiration(settings: Settings) -> None:
    settings = settings.model_copy(update={"catalog_requests_per_minute": 1})
    with TestClient(create_app(settings)) as client:
        assert client.get("/v1/themes").status_code == 200
        rejected = client.get("/v1/episodes")
        assert rejected.status_code == 429
        assert rejected.json()["error"]["code"] == "RATE_LIMITED"
        assert 1 <= int(rejected.headers["Retry-After"]) <= 60
        assert client.get("/health/ready").status_code == 200

    limiter = CatalogRateLimit(1)
    limiter.check(10.0)
    with pytest.raises(NoemaError):
        limiter.check(69.99)
    limiter.check(70.0)


def test_catalog_rate_limit_with_a_mount_prefix(settings: Settings) -> None:
    mounted = FastAPI()
    mounted.mount(
        "/preview", create_app(settings.model_copy(update={"catalog_requests_per_minute": 1}))
    )
    with TestClient(mounted) as client:
        assert client.get("/preview/v1/themes").status_code == 200
        assert client.get("/preview/v1/themes").status_code == 429
        assert client.get("/preview/health/ready").status_code == 200
