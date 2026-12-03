# Modèle C4 — Niveau 2 : Conteneurs

## Exécution locale actuelle

~~~mermaid
flowchart LR
    Editor["Poste de l’éditeur"] --> CLI["Publisher Python / Click"]
    CLI -->|"Dépose des clés versionnées"| Media["Disque local — médias"]
    CLI -->|"Remplace l’instantané sous verrou"| Catalog["Catalogue JSON local"]
    Client["Client HTTP de développement"] -->|"GET /v1/* et /media/*"| API["FastAPI / Uvicorn"]
    API -->|"Lit"| Catalog
    API -->|"Lit après contrôle de publication"| Media
~~~

FastAPI est le point HTTP d’accès au catalogue et aux médias en local. Le publisher écrit les deux médias avant que le catalogue les rende visibles.

## Cible mobile et cloud

~~~mermaid
flowchart LR
    App["Application Flutter prévue"] -->|"HTTPS GET /v1/*"| API["Cloud Run — API prévue"]
    App -->|"HTTPS GET / HEAD, Range"| GCS["Cloud Storage prévu"]
    API -->|"Lecture"| FS["Firestore prévu"]
    CLI["Publisher privé — adaptateurs prévus"] -->|"Dépose les médias"| GCS
    CLI -->|"Écrit les métadonnées"| FS
~~~

Les adaptateurs cloud et leurs contrats d’exploitation relèvent de la phase 07. [ADR-005](../decisions/ADR-005-fastapi-modular-monolith-and-storage-abstraction.md) · [ADR-006](../decisions/ADR-006-direct-media-delivery-and-range-streaming.md).
