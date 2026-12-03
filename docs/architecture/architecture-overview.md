# Vue d'ensemble de l'architecture

Les phases 01 et 02 livrent le backend et le publisher locaux. La [vue C4 des conteneurs](c4-container.md) sépare les flux implémentés de la cible mobile et cloud.

## 1. Philosophie architecturale

Noema adopte une architecture **simple, modulaire et orientée local-first**, évitant toute surarchitecture (pas de microservices, pas de bus d'événements distribué) tout en gardant des frontières nettes entre :
1. **L'application mobile Flutter (`mobile/`)** — client public feature-first.
2. **L'API REST FastAPI (`backend/`)** — monolithe modulaire en lecture seule exposant le catalogue éditorial sous `/v1/`.
3. **L'outil CLI de publication (`tools/publisher/`)** — pipeline privée de validation, normalisation FFmpeg/FFprobe et publication des médias.
4. **Le stockage** — disque local et catalogue JSON aujourd’hui. Google Cloud Storage et Firestore constituent la cible de phase 07.

## 2. Principes structurants

- **Distribution directe des médias en production** : le lecteur mobile `just_audio` streame les fichiers audio et charge les couvertures **directement depuis Google Cloud Storage** (via HTTPS avec support natif des requêtes `Range`), sans transiter par Cloud Run. En local, FastAPI expose `/media/...` avec support `206 Partial Content`.
- **Inversion de dépendances ciblée** : uniquement là où l'environnement local et le cloud divergent (`CatalogRepository` et `MediaStorage`).
- **État local uniquement sur mobile** : sans comptes utilisateurs, la progression d'écoute et les préférences vivent exclusivement dans la persistance locale de l'appareil.

## 3. Schéma global cible

```mermaid
flowchart LR
    Editor["Éditeur (Opérateur)"] -->|"CLI Python + FFmpeg"| Publisher["tools/publisher"]
    Publisher -->|"Écrit médias"| Storage["Stockage Objet (Local / GCS)"]
    Publisher -->|"Met à jour catalogue"| DB["Catalogue (JSON local / Firestore)"]
    Mobile["App Flutter (iOS / Android)"] -->|"GET /v1/* (Dio)"| API["Backend FastAPI (Local / Cloud Run)"]
    API -->|"Lit"| DB
    Mobile -->|"Stream audio HTTP Range + Covers"| Storage
```
