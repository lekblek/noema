# Vue d'ensemble de l'architecture

## 1. Philosophie architecturale

Noema adopte une architecture **simple, modulaire et orientée local-first**, évitant toute surarchitecture (pas de microservices, pas de bus d'événements distribué) tout en gardant des frontières nettes entre :
1. **L'application mobile Flutter (`mobile/`)** — client public feature-first.
2. **L'API REST FastAPI (`backend/`)** — monolithe modulaire en lecture seule exposant le catalogue éditorial sous `/v1/`.
3. **L'outil CLI de publication (`tools/publisher/`)** — pipeline privée de validation, normalisation FFmpeg/FFprobe et publication des médias.
4. **Le stockage objet et la base documentaire** — disque local + fichier JSON/SQLite en développement ; Google Cloud Storage + Firestore en production.

## 2. Principes structurants

- **Distribution directe des médias en production** : le lecteur mobile `just_audio` streame les fichiers audio et charge les couvertures **directement depuis Google Cloud Storage** (via HTTPS avec support natif des requêtes `Range`), sans transiter par Cloud Run. En local, FastAPI expose `/media/...` avec support `206 Partial Content`.
- **Inversion de dépendances ciblée** : uniquement là où l'environnement local et le cloud divergent (`CatalogRepository` et `MediaStorage`).
- **État local uniquement sur mobile** : sans comptes utilisateurs, la progression d'écoute et les préférences vivent exclusivement dans la persistance locale de l'appareil.

## 3. Schéma global

```mermaid
flowchart LR
    Editor["Éditeur (Opérateur)"] -->|"CLI Python + FFmpeg"| Publisher["tools/publisher"]
    Publisher -->|"Écrit médias"| Storage["Stockage Objet (Local / GCS)"]
    Publisher -->|"Met à jour catalogue"| DB["Catalogue (JSON local / Firestore)"]
    Mobile["App Flutter (iOS / Android)"] -->|"GET /v1/* (Dio)"| API["Backend FastAPI (Local / Cloud Run)"]
    API -->|"Lit"| DB
    Mobile -->|"Stream audio HTTP Range + Covers"| Storage
```
