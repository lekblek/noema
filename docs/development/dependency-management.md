# Gestion des dépendances

## 1. Python (`backend/`, `tools/publisher/`)

- **Outil unique** : **`uv`** (`0.12.19`). Ne jamais exécuter `pip install` globalement.
- Les fichiers `pyproject.toml` et `uv.lock` sont versionnés pour garantir des résolutions reproductibles. Exécuter `uv sync --locked` et `uv lock --check` dans chaque projet.
- Ajouter une dépendance : `uv add <paquet>` (ou `uv add --dev <paquet>` pour lint/types/tests).
- Auditer chaque verrou avec `uv audit --locked`. Pour une mise à jour, consigner le motif, la licence, la version retenue et les tests de non-régression. FFmpeg, FFprobe et les ressources Swagger embarquées se vérifient séparément du verrou Python.

## 2. Flutter / Dart (`mobile/`)

- **Outil unique** : `flutter pub add` / `flutter pub get`.
- `pubspec.lock` est versionné dans le dépôt applicatif afin de figer les résolutions exactes sur CI et machines développeurs.
- Vérifier sur `pub.dev` la compatibilité Dart `3.14.0` / Flutter `3.50.1` et les licences lors de l'ajout initial en Phase 03, notamment pour le trio `just_audio` + `audio_service` + `audio_session`.
- **Règle stricte** : n'ajouter aucun package contenant du tracking publicitaire ou analytique comportemental tiers.
