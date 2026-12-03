# ADR-009 : Infrastructure cible Google Cloud (Cloud Run, GCS, Firestore) et Firebase

- **Statut** : Acceptée
- **Date** : 2026-12-03

## Contexte
L'hébergement cible doit être managé, économique au repos et adapté aux builds mobiles Android/iOS.

## Décision
Retenir **Cloud Run** (API FastAPI conteneurisée, scale-to-zero), **Cloud Storage** (médias), **Firestore** (catalogue), **Artifact Registry**, **Secret Manager**, **Cloud Logging/Monitoring**, **GitHub Actions** (CI/CD), **Firebase Crashlytics** (crashs) et **Firebase App Distribution** (tests pré-release). Aucune ressource cloud n'est créée avant autorisation explicite et validation locale complète.
