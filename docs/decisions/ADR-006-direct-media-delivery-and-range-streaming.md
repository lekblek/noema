# ADR-006 : Distribution directe des médias depuis le stockage objet avec support HTTP Range

- **Statut** : Acceptée
- **Date** : 2026-12-03

## Contexte
Relayer des fichiers audio de 40–60 minutes à travers Cloud Run consomme inutilement du CPU, de la bande passante egress et risque des coupures sur les délais de requête HTTP/2.

## Décision
- **Production** : l'API renvoie les URLs HTTPS directes vers **Google Cloud Storage** (`storage.googleapis.com` ou domaine CDN configuré), qui supporte nativement `Accept-Ranges: bytes` et `206 Partial Content`.
- **Développement local** : FastAPI expose `/media/{path}` s'appuyant sur `LocalMediaStorage` et `FileResponse` avec support complet des en-têtes `Range`.

## Conséquences
- Démarrage rapide et seek instantané dans `just_audio`, coût Cloud Run minimal.
