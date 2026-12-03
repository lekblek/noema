# Modèle C4 — Niveau 2 : Conteneurs

```mermaid
flowchart TB
    subgraph Client["Appareil Mobile"]
        App["Application Flutter\n(Dart, Riverpod, GoRouter, just_audio, Drift)"]
    end

    subgraph Workstation["Poste Éditeur (Privé)"]
        CLI["Publisher CLI\n(Python, Typer/Click, FFmpeg/FFprobe)"]
    end

    subgraph CloudOrLocal["Backend & Données (Local ou GCP)"]
        API["API REST FastAPI\n(Python, Uvicorn — Cloud Run)"]
        Catalog["Catalogue\n(catalog.json local / Cloud Firestore)"]
        Media["Stockage Médias\n(Disque local /media / Google Cloud Storage)"]
    end

    App -->|"HTTPS JSON GET /v1/*"| API
    App -->|"HTTPS Range GET audio & images"| Media
    API -->|"Lecture métadonnées"| Catalog
    CLI -->|"Validation + Upload audio/cover"| Media
    CLI -->|"Écriture atomique métadonnées"| Catalog
```

## Responsabilités des conteneurs

| Conteneur | Technologie | Rôle |
| :--- | :--- | :--- |
| **Application Flutter** | Flutter / Dart | Interface native, cache catalogue hors-ligne, progression locale, lecture audio arrière-plan |
| **API REST FastAPI** | Python 3.14 / FastAPI | Lecture publique `/v1/sanctuary`, `/v1/episodes`, `/v1/themes`, `/v1/search`, contrat OpenAPI |
| **Publisher CLI** | Python / FFmpeg / FFprobe | Validation, transcodage/normalisation EBU R128, nettoyage couvertures, publication |
| **Catalogue** | JSON local / Firestore | Stockage structuré des thèmes, citations éditoriales et épisodes publiés |
| **Stockage Médias** | Local HTTP Range / GCS | Distribution directe des fichiers `.m4a`/`.mp3` et couvertures `.webp`/`.jpg` |
