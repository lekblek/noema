# Modèle C4 — Niveau 1 : Contexte système cible

Le catalogue HTTP local et le publisher privé sont disponibles en phase 02.5. Le client mobile et Firebase figurent dans le contexte cible.

```mermaid
flowchart TB
    Listener["Auditeur\n(Mobile iOS / Android, anonyme)"]
    Editor["Éditeur Noema\n(Opérateur interne)"]
    Noema["Système Noema\n(App mobile, API Catalogue, CLI Publication, Stockage médias)"]
    OSMedia["Système OS Audio & Partage\n(Notification Android, Control Center iOS, Share Sheet)"]
    Crashlytics["Firebase Crashlytics\n(Rapports de plantage anonymes)"]

    Listener -->|"Découvre, écoute et reprend\nles épisodes sans compte"| Noema
    Noema -->|"Contrôles média natifs\net feuille de partage"| OSMedia
    Noema -->|"Rapports techniques de plantage\nsans PII"| Crashlytics
    Editor -->|"Publie épisodes audio,\ncouvertures et notes"| Noema
```

## Acteurs et systèmes externes

- **Auditeur** : utilisateur public anonyme consultant le catalogue et écoutant les épisodes en streaming avec reprise locale.
- **Éditeur Noema** : opérateur unique préparant et publiant de nouveaux épisodes depuis son poste via `tools/publisher`.
- **OS Mobile (Android / iOS)** : gère l'audio focus, les sessions média verrouillées et le partage natif.
- **Firebase Crashlytics (prévu)** : rapports de plantage techniques en préproduction et production, sans identifiant utilisateur. Valider les réglages de collecte avant intégration.
