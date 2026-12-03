# ADR-005 : Monolithe modulaire FastAPI (uv) et abstractions Catalogue / Stockage

- **Statut** : Acceptée
- **Date** : 2026-12-03

## Contexte
Le backend doit tourner 100 % en local sans compte GCP tout en pouvant basculer proprement vers Firestore et Google Cloud Storage en production.

## Décision
Construire un **monolithe modulaire FastAPI** géré avec **`uv`**, typé avec **Pydantic v2 / Pyright**, linté avec **Ruff**, et définissant exactement deux ports d'abstraction :
1. `CatalogRepository` (`LocalJsonCatalogRepository` en local, `FirestoreCatalogRepository` en cloud).
2. `MediaStorage` (`LocalMediaStorage` en local, `GcsMediaStorage` en cloud).

## Conséquences
- Zéro couplage aux SDK GCP pendant le développement local et les tests CI.
- Pas d'abstraction superflue autour du reste de la logique métier.
