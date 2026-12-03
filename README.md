# Noema

> *Écouter. Penser. Questionner.*

**Noema** est une application mobile de podcasts et de réflexions philosophiques dédiée à la philosophie, l'existence, la conscience, la psychologie et la nature humaine. Conçue comme un sanctuaire intellectuel sobre et contemplatif, elle privilégie l'écoute attentive sans distraction, sans compte utilisateur, sans publicité ni suivi comportemental.

---

## Architecture du monorepo

L’[index de la documentation Noema](docs/README.md) relie les guides, les contrats, les décisions et les preuves de validation.

Le [socle Flutter](mobile/README.md) se lance localement sur Android et dans une fenêtre native sous Windows. Sa galerie de développement présente les composants Material 3 dans les thèmes Obsidienne et Ivoire.

```text
noema/
├── .agents/                  # Skills du projet pour Codex et Antigravity
├── backend/                  # API REST FastAPI (monolithe modulaire Python / uv)
├── design/
│   └── stitch/               # Exports graphiques originaux Google Stitch (lecture seule)
├── docs/
│   ├── architecture/         # Architecture C4, modèles, API, streaming audio, sécurité
│   ├── decisions/            # Registre et ADR (Architecture Decision Records)
│   ├── deployment/           # Docker, Google Cloud, Firebase, CI/CD, coûts, releases
│   ├── design/               # Audit Stitch, design system, tokens, spécifications écrans
│   ├── development/          # Prérequis, setup Windows, standards, tests, workflow agents
│   ├── product/              # Vision, personas, exigences, MVP, user stories, critères
│   └── roadmap/              # Feuille de route granulaire (steps.md), jalons, risques
├── infra/                    # Configurations Docker, Cloud Run, Firestore, GCS (phases futures)
├── mobile/                   # Application Flutter & Dart (architecture feature-first)
├── tools/
│   └── publisher/            # Outil CLI Python de publication privée (FFmpeg / FFprobe)
├── .env.example              # Modèle de variables d'environnement locales
├── .gitignore                # Exclusions Git (secrets, médias locaux, builds, caches)
├── AGENTS.md                 # Règles de gouvernance pour les agents IA dans ce dépôt
├── CHANGELOG.md              # Journal des versions et jalons
├── CONTRIBUTING.md           # Conventions de contribution, code et Git
├── DESIGN.md                 # Synthèse du système de design et directives UI Flutter
└── SECURITY.md               # Politique de sécurité et signalement de vulnérabilités
```

---

## Périmètre du MVP

- **Expérience d'écoute publique** : consultation libre sans compte, sans inscription, sans paiement et sans publicité.
- **Navigation éditoriale** : accueil (*Sanctuaire*), catalogue filtrable, thèmes et sujets, recherche, détails d'épisode, paramètres et page *À propos*.
- **Lecteur audio complet** : lecture en arrière-plan (`audio_service`), contrôles natifs (notification / écran verrouillé), gestion des interruptions (`audio_session`), vitesse de lecture (`0.8×` à `2.0×`), sauts `-15s` / `+30s`, mini-lecteur persistant et reprise locale automatique.
- **Partage et accessibilité** : partage natif des épisodes, thèmes clair (*Ivoire*) et sombre (*Obsidienne* par défaut), conformité WCAG 2.2 AA, états dédiés (chargement, vide, erreur réseau, audio indisponible).
- **Publication privée** : outil CLI Python validant, analysant (`ffprobe`), normalisant/transcodant (`ffmpeg`) et publiant les épisodes audio et couvertures vers le stockage local (dev) ou Cloud Storage + Firestore (prod).

---

## Stack technique cible

| Couche | Technologies |
| :--- | :--- |
| **Mobile** | Flutter `3.50.1` / Dart `3.14.0`, Material 3 (thème personnalisé), Riverpod, GoRouter, Dio, Freezed, `just_audio`, `audio_service`, `audio_session`, `cached_network_image`, Drift + `shared_preferences`, `flutter_test`, `integration_test` |
| **Backend & CLI** | Python `3.14`, FastAPI, Pydantic v2, `uv`, Uvicorn, Ruff, Pyright, Pytest, OpenAPI, FFmpeg / FFprobe `8.1`, Docker |
| **Cloud cible** | Google Cloud Run, Google Cloud Storage, Firestore, Secret Manager, Artifact Registry, Cloud Logging, Cloud Monitoring, GitHub Actions, Firebase Crashlytics, Firebase App Distribution |

---

## État actuel du projet

- **Phase 02 — Publication privée** : validation éditoriale, normalisation des médias et publication locale par le CLI. [Guide PowerShell pour les éditeurs](tools/publisher/README.md).
- **Démarrage** : depuis la racine, exécuter `Set-Location backend`, `uv sync` puis `uv run python -m app`. Voir le [guide backend](backend/README.md) pour charger un jeu de démonstration.
- **Documents clés pour démarrer** :
  - Pilotage des phases et tâches atomiques : [docs/roadmap/steps.md](docs/roadmap/steps.md)
  - Audit complet des écrans Stitch : [docs/design/stitch-export-audit.md](docs/design/stitch-export-audit.md)
  - Vue d'ensemble de l'architecture : [docs/architecture/architecture-overview.md](docs/architecture/architecture-overview.md)
  - Installation locale Windows : [docs/development/windows-setup.md](docs/development/windows-setup.md)
  - Règles des agents : [AGENTS.md](AGENTS.md)

---

## Licence et ressources

Les exports originaux situés dans `design/stitch/` servent de référence visuelle initiale et ne doivent pas être modifiés. Aucun déploiement cloud ni ressource payante n'est créé sans validation explicite.
