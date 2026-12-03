# Backlog produit

## 1. Backlog MVP (Priorité P0 — Obligatoire pour V1.0)

- API `/v1/sanctuary`, `/v1/episodes`, `/v1/episodes/{slug}`, `/v1/themes`, `/v1/search` + OpenAPI.
- CLI `noema-publish` avec normalisation FFmpeg (`-16 LUFS`, `.m4a` faststart) et couverture WebP sans EXIF.
- Application Flutter : Splash, Sanctuaire, Catalogue + filtres, Thèmes, Recherche, Détails épisode, Lecteur plein écran, Mini-lecteur persistant, Paramètres, À propos.
- États résilients : Chargement (skeleton), Vide, Erreur réseau (+ mode catalogue hors-ligne), Audio indisponible.
- Lecture en arrière-plan, contrôles natifs, gestion interruptions, vitesse `0.8×`–`2.0×`, `-15s`/`+30s`, reprise locale SQLite, partage natif.
- Thèmes sombre (*Obsidienne*) et clair (*Ivoire*) conformes WCAG 2.2 AA.

## 2. Backlog Post-MVP (Priorité P2 — V1.1+)

- Téléchargement hors-ligne explicite des fichiers audio.
- Minuterie de sommeil (*Sleep timer*) avec fondu progressif.
- Chapitrage et transcriptions synchronisées.
- Flux RSS public généré automatiquement.
- Support CarPlay / Android Auto.
