---
name: noema-python-fastapi
description: >-
  Guides Python development for the Noema FastAPI backend and private publisher CLI.
  Use when implementing API endpoints, Pydantic models, storage/catalog adapters, FFmpeg pipelines, or pytest suites.
---

# Noema Python & FastAPI Guidelines

## Tooling & Environment

- Manage environments and dependencies strictly via `uv` (`uv sync`, `uv add`, `uv run ...`). Never run global `pip install`.
- Target Python `>= 3.12` (compatible with local Python `3.14`).
- Quality checks required after every edit:
  - `uv run ruff check .`
  - `uv run ruff format --check .`
  - `uv run pyright`
  - `uv run pytest`

## Architecture Rules

1. **Modular monolith**: Organize `backend/app/` by cohesive modules (`core`, `catalog`, `media`, `health`) with explicit Pydantic v2 schemas and repository/storage protocols (`CatalogRepository`, `MediaStorage`).
2. **Versioned public REST API**: All public endpoints live under `/v1/`, strictly read-only, documented via OpenAPI.
3. **Local-first**: Default to local JSON/SQLite catalog and local filesystem media storage with HTTP `Range` (`206 Partial Content`) support so development requires zero cloud dependencies.
4. **FFmpeg / FFprobe safety**: Always invoke binaries via `subprocess.run([...], shell=False, check=True, timeout=...)` with validated absolute paths and explicit allowed MIME/codec checks.
5. **Centralized error handling**: Return consistent RFC 7807-style or structured JSON error payloads (`code`, `message`, `request_id`) without leaking stack traces.
