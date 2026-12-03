# ADR-001 : Organisation du projet en monorepo unifié

- **Statut** : Acceptée
- **Date** : 2026-12-03

## Contexte
Noema associe une application mobile Flutter, une API REST Python/FastAPI, un CLI privé de publication et des configurations d'infrastructure.

## Décision
Regrouper l'ensemble dans un **monorepo unique** (`mobile/`, `backend/`, `tools/publisher/`, `infra/`, `design/`, `docs/`).

## Conséquences
- **Positives** : cohérence des contrats API/OpenAPI entre backend et mobile, documentation et feuille de route unifiées, workflows CI/CD filtrables par chemin.
- **Négatives** : nécessite un `.gitignore` rigoureux pour isoler les caches Dart/Flutter et Python (`uv`) et des pipelines CI déclenchées par sous-dossier.
