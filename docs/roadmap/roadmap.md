# Feuille de route globale — Noema

## Vue d'ensemble des phases

| Phase | Titre | Objectif principal |
| :--- | :--- | :--- |
| **Phase 00** | Initialisation & Architecture | Audit Stitch, environnement, docs, architecture, ADRs, roadmap, règles agents |
| **Phase 01** | Backend FastAPI Local & Contrat OpenAPI | API `/v1/`, `LocalJsonCatalogRepository`, `LocalMediaStorage` + `Range`, tests Pytest |
| **Phase 02** | Outil CLI de Publication Privée | CLI `tools/publisher`, validation Pydantic, FFprobe/FFmpeg EBU R128, Pillow, seed local |
| **Phase 02.5** | Audit et consolidation des fondations | Revue phases 00 à 02, corrections, preuves et passation Flutter |
| **Phase 03** | Socle Mobile Flutter & Design System | Projet Flutter, polices, thème M3 Stitch (sombre/clair), composants de base, Golden tests |
| **Phase 04** | Écrans éditoriaux, Navigation & Cache | GoRouter, Dio, Drift cache, Sanctuaire, Catalogue, Thèmes, Recherche, Détails, Paramètres, À propos |
| **Phase 05** | Lecteur Audio, Arrière-plan & Reprise Locale | `just_audio` + `audio_service` + `audio_session`, mini-lecteur, plein écran, reprise SQLite, partage |
| **Phase 06** | Qualité, Accessibilité, Sécurité & Tests E2E | Audit WCAG 2.2 AA, tests d'intégration bout-en-bout, revue sécurité et performance |
| **Phase 07** | Infrastructure Cloud, Docker & CI/CD | Docker, adaptateurs Firestore & GCS, Cloud Run (sur accord), GitHub Actions, Crashlytics |
| **Phase 08** | Préparation Release Android & iOS | Signature, Firebase App Distribution, builds release, validation finale pré-lancement |

Le pilotage détaillé tâche par tâche se trouve dans [steps.md](./steps.md).
