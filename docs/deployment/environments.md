# Environnements de déploiement

| Environnement | Catalogue | Médias | API | Mobile |
| :--- | :--- | :--- | :--- | :--- |
| **local** | Fichier JSON local (`./data/local/catalog.json`) | Disque local (`./storage/media/`) via `/media/` | Uvicorn `127.0.0.1:8000` | Debug (`--dart-define NOEMA_ENV=local`) |
| **staging** | Firestore (`noema-staging`, préfixe dédié) | Bucket GCS staging | Cloud Run (`noema-api-staging`) | Firebase App Distribution |
| **production** | Firestore (`noema-prod`) | Bucket GCS prod (+ CDN optionnel) | Cloud Run (`noema-api-prod`) | Google Play / App Store |

> **Règle Phase 00** : seul l'environnement `local` est utilisé tant que l'autorisation explicite de création de ressources cloud n'est pas donnée.
