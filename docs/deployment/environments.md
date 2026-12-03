# Environnements de déploiement

| Environnement | Catalogue | Médias | API | Mobile |
| :--- | :--- | :--- | :--- | :--- |
| **local** | Fichier JSON local (`./data/local/catalog.json`) | Disque local (`./storage/media/`) via `/media/` | Uvicorn `127.0.0.1:8000` | Debug (`--dart-define NOEMA_ENV=local`) |
| **staging (cible)** | Firestore (`noema-staging`, préfixe dédié) | Bucket GCS staging | Cloud Run (`noema-api-staging`) | Firebase App Distribution |
| **production (cible)** | Firestore (`noema-prod`) | Bucket GCS prod (+ CDN optionnel) | Cloud Run (`noema-api-prod`) | Google Play / App Store |

Les labels `staging` et `prod` du backend actuel désactivent les routes médias et documentation locales. Les adaptateurs cloud restent prévus en phase 07 et leur déploiement dépend d’une autorisation explicite. [Configuration actuelle](../development/configuration.md).
