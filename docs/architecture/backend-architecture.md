# Architecture Backend (FastAPI)

## 1. Monolithe modulaire

```text
backend/
├── pyproject.toml                   # Dépendances gérées via uv, config Ruff & Pyright
├── uv.lock
├── app/
│   ├── main.py                      # Factory create_app(), lifespan, CORS, middlewares, routers
│   ├── core/
│   │   ├── config.py                # Pydantic BaseSettings par environnement
│   │   ├── logging.py               # Logs structurés JSON (prod) / lisibles (local)
│   │   ├── errors.py                # Exceptions domaine + handlers FastAPI unifiés
│   │   └── security.py              # Headers sécurité HTTP, rate limiting léger
│   ├── catalog/
│   │   ├── domain.py                # Modèles métier (Episode, Theme, Quote, SanctuarySnapshot)
│   │   ├── schemas.py               # Contrats Pydantic v2 entrée/sortie API /v1/
│   │   ├── repository.py            # Protocol CatalogRepository
│   │   ├── local_repo.py            # Implémentation fichier JSON atomique (dev)
│   │   ├── firestore_repo.py        # Implémentation Google Cloud Firestore (prod)
│   │   ├── service.py               # Tri, filtrage thème, recherche normalisée, projection
│   │   └── router.py                # Routes /v1/sanctuary, /v1/episodes, /v1/themes, /v1/search
│   ├── media/
│   │   ├── storage.py               # Protocol MediaStorage (resolve_url, put, exists)
│   │   ├── local_storage.py         # Stockage disque + validation path traversal
│   │   ├── gcs_storage.py           # Adaptateur Google Cloud Storage
│   │   └── router.py                # Route /media/{path:path} active en mode local uniquement
│   └── health/
│       └── router.py                # /health/live et /health/ready
└── tests/
```

## 2. Choix clés

- **Lecture seule publique** : aucune route `POST`/`PUT`/`DELETE` exposée sur l'API publique.
- **Zéro état en mémoire critique** : chaque instance Cloud Run est totalement stateless ; un cache mémoire TTL court (optionnel, ex. 30 s) sur le catalogue peut réduire les lectures Firestore sans compromettre la cohérence.
- **OpenAPI natif** : FastAPI génère automatiquement `/openapi.json` (activable/désactivable selon environnement) et sert de contrat partagé pour les tests de non-régression mobile/backend.
