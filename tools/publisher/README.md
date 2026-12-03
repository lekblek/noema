# Outil de publication privé (`tools/publisher/`)

Outil CLI Python privé destiné à préparer, valider, normaliser (via **FFmpeg / FFprobe**) et publier des épisodes audio et des couvertures pour **Noema**.

> **Statut Phase 00** : répertoire réservé. L'implémentation débute en **Phase 02** selon [docs/roadmap/steps.md](../../docs/roadmap/steps.md).

## Responsabilités prévues

- Validation des métadonnées d'épisode (YAML/JSON + schéma Pydantic partagé).
- Vérification technique des fichiers audio via `ffprobe` (codec, durée exacte, fréquence d'échantillonnage, intégrité).
- Normalisation/transcodage audio (AAC/MP3 constant/optimisé streaming, loudness EBU R128 `-16 LUFS`) et traitement des couvertures (redimensionnement, suppression EXIF, WebP/JPEG).
- Publication atomique vers le backend cible (disque local + catalogue JSON en dev ; Google Cloud Storage + Firestore en production).
