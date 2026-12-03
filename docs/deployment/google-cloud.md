# Infrastructure cible Google Cloud (GCP)

> **Important** : aucune ressource GCP ne doit être provisionnée sans autorisation explicite de l'utilisateur. `gcloud` CLI n'est pas encore installé sur ce poste (à installer en Phase 07).

## 1. Services retenus

- **Google Cloud Run** : hébergement serverless de l'API FastAPI (`min-instances=0`, `region=europe-west1`, `concurrency=80`, compte de service dédié à privilèges minimaux).
- **Google Cloud Storage (GCS)** : bucket dédié aux fichiers audio `.m4a`/`.mp3` et couvertures `.webp`, distribuant les médias **directement** aux clients mobiles (support natif HTTP `Range` et `Cache-Control`).
- **Cloud Firestore** (mode natif) : stockage des collections `themes`, `episodes`, `quotes` avec index composites pour le tri par date/numéro et le filtrage par thème.
- **Artifact Registry** : registre privé Docker pour les images du backend.
- **Secret Manager** : stockage sécurisé de toute configuration sensible.
- **Cloud Logging & Cloud Monitoring** : centralisation des logs JSON et alertes sur taux d'erreurs `5xx` et latence P95.

## 2. Principe du moindre privilège (IAM)

- Compte de service Cloud Run (`noema-api-sa`) : `roles/datastore.viewer` (lecture seule Firestore) + écriture logs/métriques uniquement.
- Compte de service Publisher (`noema-publisher-sa`, utilisé en privé uniquement) : `roles/datastore.user` + `roles/storage.objectAdmin` sur le bucket médias.
