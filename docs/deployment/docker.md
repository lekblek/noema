# Conteneurisation Docker cible

L’image et la configuration Docker restent à créer en phase 07. Les paramètres ci-dessous guident cette implémentation.

## 1. Image Backend (`backend/Dockerfile`)

- **Base** : image Python officielle légère (`python:3.14-slim` ou `3.13-slim` selon compatibilité image officielle lors de la Phase 07) avec build multi-stage utilisant `uv`.
- **Utilisateur non-root** : création d'un utilisateur applicatif dédié (`noema`) sans privilèges root.
- **Port** : écoute sur `$PORT` (`8080` par défaut sur Cloud Run, `8000` en local).
- **Serveur ASGI** : `uvicorn app.main:create_app --factory --host 0.0.0.0 --port ${PORT:-8080} --proxy-headers`.
- **Aucune clé embarquée** : configuration injectée exclusivement par variables d'environnement / Secret Manager.

## 2. Docker Compose local (optionnel)

Un `docker-compose.yml` dans `infra/` permettra de valider l'exécution conteneurisée du backend localement avant tout push vers Artifact Registry.
