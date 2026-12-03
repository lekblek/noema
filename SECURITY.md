# SECURITY.md — Politique de sécurité

## 1. Posture de sécurité du MVP

Noema ne collecte aucune donnée personnelle et ne gère aucun compte utilisateur dans le MVP :
- Aucun mot de passe, session utilisateur, token JWT client ou cookie de suivi.
- Aucune donnée de paiement ni profil comportemental.
- La progression d'écoute et les préférences (thème, vitesse) sont stockées uniquement en local sur l'appareil de l'auditeur.

## 2. Surfaces exposées et contrôles

- **API publique** : strictement en lecture seule (`GET /v1/...`), validation des paramètres via Pydantic, limitation de débit (rate limiting), en-têtes de sécurité HTTP, CORS restreint.
- **Publication privée** : réalisée via le CLI Python dédié (`tools/publisher/`) avec validation stricte des fichiers audio/images (extension, magic bytes, analyse `ffprobe`, taille maximale, assainissement des noms de fichiers contre le path traversal).
- **Secrets** : gérés via variables d'environnement locales (`.env` non versionné) en développement et **Google Cloud Secret Manager** en production.

## 3. Signalement d'une vulnérabilité

Ne pas ouvrir d'issue publique pour une faille de sécurité sensible. Contacter directement le mainteneur du dépôt en précisant :
- Le composant concerné (`mobile/`, `backend/`, `tools/publisher/`, `infra/`).
- Les étapes de reproduction ou la preuve de concept minimale.
- L'impact potentiel et les pistes de correction.

Pour l'architecture de sécurité détaillée, consulter [docs/architecture/security-architecture.md](docs/architecture/security-architecture.md).
