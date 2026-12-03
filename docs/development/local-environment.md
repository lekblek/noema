# Environnement local de développement

## 1. Principe Local-First

Toute la chaîne Noema fonctionne sans accès cloud ni compte GCP :
1. `tools/publisher` lit des brouillons locaux, normalise l'audio via `ffmpeg`, vérifie via `ffprobe`, écrit dans `./storage/media/` et met à jour `./data/local/catalog.json`.
2. `backend/` démarre Uvicorn sur `http://127.0.0.1:8000`, lit `./data/local/catalog.json` et sert `/media/...` avec support HTTP `Range`.
3. `mobile/` pointe vers `http://10.0.2.2:8000/v1` (émulateur Android) ou `http://127.0.0.1:8000/v1` (via `adb reverse`).

## 2. Démarrage type (à partir des Phases 01–03)

```powershell
# 1. Copier le modèle d'environnement
Copy-Item .env.example .env

# 2. Backend (dans backend/)
uv sync
uv run uvicorn app.main:app --reload --host 127.0.0.1 --port 8000

# 3. Publication d'un jeu de test (dans tools/publisher/)
uv sync
uv run noema-publish seed-themes ../../data/seed/themes.yaml
uv run noema-publish publish ../../data/seed/ep-017

# 4. Mobile (dans mobile/)
flutter pub get
flutter run --dart-define=NOEMA_API_BASE_URL=http://10.0.2.2:8000/v1
```
