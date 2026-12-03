# Intégration Firebase

> **Important** : `firebase` CLI n'est pas encore installé et aucun projet Firebase n'est créé en Phase 00.

## 1. Services Firebase retenus dans le périmètre MVP

1. **Firebase Crashlytics** :
   - Collecte des plantages natifs (Android/iOS) et exceptions Dart non gérées en `staging` et `production`.
   - Aucune collecte en environnement `local`.
   - Upload automatique des symboles de débogage (`dSYM` iOS et mapping R8/ProGuard Android).
2. **Firebase App Distribution** :
   - Distribution des builds internes Android (`.apk`/`.aab`) et iOS ad-hoc aux testeurs avant publication sur les stores.

## 2. Services Firebase explicitement exclus du MVP

- Firebase Authentication (aucun compte utilisateur).
- Firebase Analytics comportemental / événements marketing (conformité Privacy by Design).
- Firebase Cloud Messaging (aucune notification push marketing).
