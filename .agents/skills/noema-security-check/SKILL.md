---
name: noema-security-check
description: >-
  Verifies Noema MVP security, privacy, and media-handling boundaries.
  Use when adding API endpoints, file upload/ingestion logic, caching, deep links, or deployment configs.
---

# Noema Security & Privacy Checklist

1. **MVP scope & privacy**: Confirm zero user accounts, zero tracking SDKs, zero behavioral analytics, and strictly local-only playback progress.
2. **No secrets in repo**: Check `.env`, service account JSONs, keystores, and API keys are never committed or logged.
3. **Path traversal protection**: Validate and normalize all episode IDs, slugs, and local media paths (`Path.resolve().is_relative_to(media_root)`).
4. **Media ingestion validation**: Verify file extension, magic bytes/container via `ffprobe` or image parser (Pillow), enforce size limits, strip unsafe EXIF/metadata on covers.
5. **Public API hardening**: Enforce read-only methods on `/v1/`, strict Pydantic query parameter bounds (`limit`, `q` length), rate limiting, and restrictive CORS.
6. **Cloud safety**: Never provision paid GCP/Firebase resources without explicit user confirmation.
