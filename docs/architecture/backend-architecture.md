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
│   │   ├── errors.py                # Traduction FastAPI des exceptions du domaine
│   │   └── security.py              # Headers sécurité HTTP, rate limiting léger
│   ├── catalog/
│   │   ├── domain.py                # Modèles métier (Episode, Theme, EditorialQuote, CatalogSnapshot)
│   │   ├── schemas.py               # Contrats Pydantic v2 entrée/sortie API /v1/
│   │   ├── repository.py            # Protocol CatalogRepository
│   │   ├── local_repo.py            # Implémentation fichier JSON atomique (dev)
│   │   ├── service.py               # Tri, filtrage thème, recherche normalisée, projection
│   │   └── router.py                # Routes /v1/sanctuary, /v1/episodes, /v1/themes, /v1/search
│   ├── media/
│   │   ├── storage.py               # Contrats d’accès et d’écriture des médias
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
atomiquement. Le publisher sérialise l’écriture du catalogue avec un verrou et relit l’instantané sous verrou avant la publication. [Séquence de publication et récupération](audio-publication.md#publication-et-récupération).

`/health/live` mesure la disponibilité du processus. `/health/ready` valide
l’instantané du catalogue. L’absence de fichier correspond à un premier démarrage
vide. Un catalogue illisible, mal formé ou incohérent produit `503` sur la
sonde de disponibilité et sur les lectures qui en dépendent.

Les adaptateurs Firestore et GCS restent planifiés pour la phase 07.

- **Lecture seule publique** : aucune route `POST`/`PUT`/`DELETE` exposée sur l'API publique.
- **État local** : le quota de requêtes est en mémoire par processus. Le catalogue et les médias restent les sources de vérité. La politique de cache d’une éventuelle intégration Firestore relève de la phase 07.
- **OpenAPI natif** : FastAPI génère automatiquement `/openapi.json` (activable/désactivable selon environnement) et sert de contrat partagé pour les tests de non-régression mobile/backend.
