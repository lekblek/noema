# ADR-007 : Publication privée via CLI Python autonome avec FFmpeg et FFprobe

- **Statut** : Acceptée
- **Date** : 2026-12-03

## Contexte
Le MVP nécessite un outil Python simple de publication privée des épisodes, sans construire ni sécuriser un back-office web d'administration.

## Décision
Développer `tools/publisher/` en Python (`uv`) utilisant **FFprobe** pour valider les flux audio et extraire la durée exacte, **FFmpeg** pour normaliser le loudness (EBU R128 `-16 LUFS`) et transcoder en AAC-LC `.m4a` (`-movflags +faststart`), et Pillow pour normaliser les couvertures en WebP `800×800px` sans EXIF.

## Conséquences
- Aucune surface d'upload exposée publiquement sur Internet.
- Qualité audio homogène sur l'ensemble du catalogue et même pipeline en local et vers le cloud.
