# Architecture Backend (FastAPI)

## 1. Monolithe modulaire

```text
backend/
├── pyproject.toml                   # Dépendances gérées via uv, config Ruff & Pyright
├── uv.lock
├── app/
│   ├── main.py                      # Factory create_app(), lifespan, CORS et routeurs
│   ├── export_openapi.py            # Export du contrat versionné
│   ├── core/
│   │   ├── config.py                # Pydantic BaseSettings par environnement
│   │   ├── logging.py               # Logs structurés JSON (prod) / lisibles (local)
│   │   ├── errors.py                # Exceptions domaine + handlers FastAPI unifiés
│   │   └── security.py              # Headers sécurité HTTP, rate limiting léger
│   ├── catalog/
│   │   ├── domain.py                # Modèles métier (Episode, Theme, EditorialQuote, CatalogSnapshot)
│   │   ├── schemas.py               # Contrats Pydantic v2 entrée/sortie API /v1/
│   │   ├── repository.py            # Protocol CatalogRepository
│   │   ├── local_repo.py            # Implémentation fichier JSON atomique (dev)
│   │   ├── service.py               # Tri, filtrage thème, recherche normalisée, projection
│   │   └── router.py                # Routes /v1/sanctuary, /v1/episodes, /v1/themes, /v1/search
│   ├── media/
│   │   ├── storage.py               # Protocol MediaStorage (resolve_public_url, exists)
│   │   ├── local_storage.py         # Stockage disque + validation path traversal
│   │   └── router.py                # Route /media/{path:path} active en mode local uniquement
│   └── health/
│       └── router.py                # /health/live et /health/ready
├── openapi.json                     # Contrat généré et testé
└── tests/
```

## 2. Choix clés

Chaque opération catalogue lit un instantané JSON validé. FastAPI traite les
lectures disque synchrones dans son pool de threads. Le dépôt local écrit
dans un fichier temporaire sur le même volume, puis remplace le catalogue
atomiquement. Le dernier instantané écrit remplace le précédent. La publication
privée décidera en phase 02 comment coordonner les mises à jour éditoriales.

`/health/live` mesure la disponibilité du processus. `/health/ready` valide
l’instantané du catalogue. L’absence de fichier correspond à un premier démarrage
vide. Un catalogue illisible, mal formé ou incohérent produit `503` sur la
sonde de disponibilité et sur les lectures qui en dépendent.

Les adaptateurs Firestore et GCS restent planifiés pour la phase 07.

- **Lecture seule publique** : aucune route `POST`/`PUT`/`DELETE` exposée sur l'API publique.
- **Zéro état en mémoire critique** : chaque instance Cloud Run est totalement stateless ; un cache mémoire TTL court (optionnel, ex. 30 s) sur le catalogue peut réduire les lectures Firestore sans compromettre la cohérence.
- **OpenAPI natif** : FastAPI génère automatiquement `/openapi.json` (activable/désactivable selon environnement) et sert de contrat partagé pour les tests de non-régression mobile/backend.
