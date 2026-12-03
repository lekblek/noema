# Modèle C4 — Niveau 3 : Composants

## Backend et publisher locaux

~~~mermaid
flowchart LR
    CatalogRouter["Routeur /v1"] --> Service["CatalogService"]
    HealthRouter["Routeur /health"] --> JsonRepo["Dépôt JSON local"]
    Service --> RepoPort["CatalogRepository"]
    RepoPort --> JsonRepo
    Service --> StoragePort["MediaStorage pour les URL"]
    StoragePort --> LocalStorage["Disque média local"]
    MediaRouter["Routeur /media (local/test)"] -->|"Autorisation par l’instantané publié"| Service
    MediaRouter --> LocalStorage
    MediaRouter --> FileResponse["Starlette FileResponse"]
    Publisher["CLI et pipeline de publication"] --> JsonRepo
    Publisher --> LocalStorage
    Publisher --> Journal["Verrou et journal d’intention"]
    Publisher --> MediaProcessing["FFmpeg, FFprobe et Pillow"]
~~~

Les exceptions métier se traduisent dans l’enveloppe HTTP à la frontière FastAPI. Le CLI utilise les modèles métier et les adaptateurs sans passer par les routeurs. [Erreurs](error-handling.md) · [Flux de publication](audio-publication.md).

## Application Flutter prévue

~~~mermaid
flowchart TB
    UI["Vues et widgets"] --> Providers["Riverpod — état et données"]
    Providers --> CatalogRepo["Catalogue — Dio et cache Drift"]
    Providers --> ProgressRepo["Progression locale — Drift"]
    Providers --> SettingsRepo["Préférences — SharedPreferences"]
    Providers --> AudioCtrl["AudioController"]
    AudioCtrl --> AudioHandler["NoemaAudioHandler / audio_service / just_audio / audio_session"]
~~~

[Structure mobile et navigation](mobile-architecture.md).
