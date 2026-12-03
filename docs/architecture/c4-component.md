# Modèle C4 — Niveau 3 : Composants

## 1. Composants de l'API FastAPI (`backend/app/`)

```mermaid
flowchart LR
    Router["API Routers (/v1/*)\nsanctuary, episodes, themes, search, health"] --> Service["CatalogService\nLogique métier, filtres, recherche, pagination"]
    Service --> RepoPort["Protocol CatalogRepository"]
    RepoPort --> JsonRepo["LocalJsonCatalogRepository"]
    RepoPort --> FsRepo["FirestoreCatalogRepository"]
    MediaRouter["MediaRouter (/media/* dev only)"] --> StoragePort["Protocol MediaStorage"]
    StoragePort --> LocalStorage["LocalMediaStorage"]
    StoragePort --> GcsStorage["GcsMediaStorage"]
    Errors["Central Error Handler"] -.-> Router
```

## 2. Composants de l'Application Flutter (`mobile/lib/`)

```mermaid
flowchart TB
    UI["Presentation (Screens & Widgets)\nSanctuary, Catalogue, Themes, Search, Details, Player, Settings"] --> Providers["Riverpod Providers / Notifiers"]
    Providers --> CatalogRepo["CatalogRepository\n(Dio + Drift Cache)"]
    Providers --> ProgressRepo["PlaybackProgressRepository\n(Drift SQLite)"]
    Providers --> SettingsRepo["SettingsRepository\n(SharedPreferences)"]
    Providers --> AudioCtrl["AudioController"]
    AudioCtrl --> AudioHandler["NoemaAudioHandler\n(audio_service + just_audio + audio_session)"]
```
