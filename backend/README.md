# Backend (`backend/`)

API REST **FastAPI** (monolithe modulaire Python géré avec `uv`).

> **Statut Phase 00** : répertoire réservé. L'initialisation du projet Python (`pyproject.toml`, `uv`, modules `core`, `catalog`, `media`, tests Pytest) débute en **Phase 01** selon [docs/roadmap/steps.md](../docs/roadmap/steps.md).

## Architecture prévue

- `app/core/` : configuration Pydantic Settings, journalisation structurée, gestion centralisée des erreurs.
- `app/catalog/` : modèles de domaine, schémas API `/v1/`, service catalogue et adaptateurs (`LocalJsonCatalogRepository`, `FirestoreCatalogRepository`).
- `app/media/` : abstraction `MediaStorage` (`LocalMediaStorage` avec endpoint `/media` supportant HTTP `Range`, `GcsMediaStorage` avec URLs publiques/signées directes).
- `app/health/` : sondes `/health/live` et `/health/ready`.
- `tests/` : suite Pytest complète (unitaires + intégration API).
