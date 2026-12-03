# Gestion des dépendances

## 1. Python (`backend/`, `tools/publisher/`)

- **Outil unique** : **`uv`** (`0.12.19`). Ne jamais exécuter `pip install` globalement.
- Les fichiers `pyproject.toml` et `uv.lock` sont versionnés pour garantir des builds reproductibles en local, CI et Docker (`uv sync --frozen`).
- Ajouter une dépendance : `uv add <paquet>` (ou `uv add --dev <paquet>` pour lint/types/tests).
- Auditer les vulnérabilités avant release : `uv run pip-audit` (ou contrôle équivalent en CI).

## 2. Flutter / Dart (`mobile/`)

- **Outil unique** : `flutter pub add` / `flutter pub get`.
- `pubspec.lock` est versionné dans le dépôt applicatif afin de figer les résolutions exactes sur CI et machines développeurs.
- Vérifier sur `pub.dev` la compatibilité Dart `3.14.0` / Flutter `3.50.1` et les licences lors de l'ajout initial en Phase 03, notamment pour le trio `just_audio` + `audio_service` + `audio_session`.
- **Règle stricte** : n'ajouter aucun package contenant du tracking publicitaire ou analytique comportemental tiers.
