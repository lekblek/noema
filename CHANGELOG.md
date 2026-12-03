# CHANGELOG.md

Toutes les évolutions notables du projet **Noema** sont documentées dans ce fichier selon le format [Keep a Changelog](https://keepachangelog.com/fr/1.1.0/).

## [Unreleased]

### Socle Flutter — Phase 03

- Projet Android/iOS en français, thème Obsidienne par défaut et thème Ivoire.
- Polices locales sous OFL 1.1, emblème vectoriel, icônes natives et couverture de repli.
- Treize composants réutilisables, galerie de développement et tests de contraste, d’accessibilité et de rendu.

### Consolidation — Phase 02.5

- Contrat HTTP local précisé pour la revalidation et les métadonnées média. Swagger hors ligne livré dans le package backend.
- Catalogue JSON mis en cache par version du fichier. Les remplacements atomiques restent immédiatement visibles.
- Validation du publisher sur copies temporaires bornées et confirmation de l’état réellement publié après incident d’écriture.
- Audit reproductible, preuves de recette et passation Flutter documentés.

### Added — Phase 02 (Publication privée)

- CLI `noema-publish` pour valider et simuler, normaliser l’audio et la couverture, publier un épisode et synchroniser les thèmes.
- Verrou par catalogue et journal de reprise pour préserver les médias et les épisodes existants.
- Modèle YAML de publication et catalogue isolé reproductible avec `noema-demo`.

### Added — Phase 01 (Backend FastAPI local)

- API éditoriale en lecture seule avec Sanctuaire, épisodes, thèmes, recherche accentuée et sondes de santé.
- Catalogue JSON local validé et remplaçable atomiquement. Audio et couvertures des épisodes publiés servis avec HTTP Range.
- Cache conditionnel, erreurs HTTP corrélées et contrat OpenAPI exporté. Swagger est disponible hors ligne en développement.
- Données fictives, médias synthétiques et tests backend.

### Added — Phase 00 (Initialisation & Architecture)
- Audit complet des 13 écrans HTML et du design system Google Stitch (`design/stitch/`).
- Analyse de l'environnement de développement local (Windows, Flutter `3.50.1`, Dart `3.14.0`, Python `3.14.10`, `uv 0.12.19`, FFmpeg/FFprobe `8.1`, Docker `29.10.1`, Android SDK).
- Documentation racine complète (`README.md`, `AGENTS.md`, `DESIGN.md`, `CONTRIBUTING.md`, `SECURITY.md`, `.gitignore`, `.env.example`).
- Documentation produit (`docs/product/`), design (`docs/design/`), architecture (`docs/architecture/`), décisions ADR (`docs/decisions/`), développement (`docs/development/`), déploiement (`docs/deployment/`) et feuille de route granulaire (`docs/roadmap/`).
- Squelette du monorepo (`mobile/`, `backend/`, `tools/publisher/`, `infra/`).
- Skills Antigravity spécifiques au projet (`.agents/skills/`).
