# Configuration des agents Noema

## 1. État réel inspecté dans l'installation Antigravity (Phase 00)

### Plugins déjà installés (`~/.gemini/config/plugins/`)
- **`data-agent-kit-plugin`** : suite Google Cloud Data Agent Kit (outils MCP Firestore `dak-firestore`, Cloud Storage `dak-gcs`, BigQuery, etc., et skills `accidental-data-loss-prevention`, `enforcing-resource-attribution`, `managing-python-dependencies`).

### Skills globaux déjà disponibles (`~/.agents/skills/` et intégrés)
- **Qualité & Revue** : `code-review-and-quality`, `code-simplification`, `debugging-and-error-recovery`, `test-driven-development`, `constraint-driven-development`, `doubt-driven-development`.
- **Architecture & Docs** : `spec-driven-development`, `planning-and-task-breakdown`, `documentation-and-adrs`, `api-and-interface-design`, `source-driven-development`, `incremental-implementation`.
- **UI & Accessibilité** : `accessibility-engineering`, `frontend-design`, `frontend-ui-engineering`, `browser-testing-with-devtools`.
- **Sécurité, Perf & Ops** : `security-and-hardening`, `performance-optimization`, `observability-and-instrumentation`, `ci-cd-and-automation`, `git-workflow-and-versioning`, `shipping-and-launch`.
- **Système Antigravity** : `agy-customizations`, `using-agent-skills`, `run-workflow`, `plugin`.

### Personnalisations créées pour Noema (mécanismes officiels Antigravity)
- **`AGENTS.md`** (racine) : règles toujours actives pour l'ensemble du monorepo (périmètre MVP, fidélité Stitch, interdiction WebView/tracking, protocole en 11 étapes).
- **Skills projet sous `.agents/skills/`** (découverts automatiquement par Antigravity) :
  - `noema-phase-workflow` : exécution rigoureuse du cycle de phase en 11 étapes.
  - `noema-flutter-ui` : contraintes UI Flutter natives, jetons Stitch et correctifs WCAG AA.
  - `noema-python-fastapi` : conventions FastAPI, `uv`, Ruff, Pyright, Pytest et sécurité FFmpeg.
  - `noema-security-check` : garde-fous confidentialité, validation média et durcissement API.

## 2. Plugins officiels du Marketplace recommandés (non encore installés)

L'inspection du Marketplace Antigravity a identifié les plugins pertinents suivants (à ajouter depuis la carte Marketplace si souhaité, jamais installés automatiquement sans validation utilisateur) :

| Plugin | ID Marketplace | Responsabilité pour Noema |
| :--- | :--- | :--- |
| **Dart and Flutter** | `antigravity-plugins-official/plugin/flutter` | Skills, règles, agents et serveur MCP Dart officiels pour `mobile/` |
| **Google Developer Knowledge** | `antigravity-plugins-official/plugin/google-developer-knowledge` | Documentation officielle Google Cloud, Android, Firebase et Flutter (requiert ADC ou clé API) |
| **Google Cloud Developer** | `antigravity-plugins-official/plugin/google-cloud-developer` | Bonnes pratiques `gcloud`, onboarding projet, validation sécurité CLI (inclut Developer Knowledge MCP) |
| **Firebase** | `antigravity-plugins-official/plugin/firebase` | Intégration Crashlytics et App Distribution |
| **Context7** | `antigravity-plugins-partners/plugin/context7` | Recherche documentaire à jour par version (FastAPI, Pydantic, Riverpod, GoRouter, `just_audio`) |

> **Note sur Google Stitch MCP** : aucun plugin Stitch MCP n'est présent dans le catalogue Marketplace actuel ; les exports Stitch fournis localement dans `design/stitch/` servent de référence directe.

## 3. Utilisation avec Codex

Codex lit les règles du dépôt dans `AGENTS.md` et découvre les quatre skills
Noema dans `.agents/skills/`. Antigravity conserve la même arborescence
et les mêmes manifestes. La session Codex de phase 01 a chargé
`noema-phase-workflow`, `noema-python-fastapi` et `noema-security-check`.
Les outils de qualité et le client de test sont installés par `uv sync` selon
le verrou du backend. Aucun plugin ni serveur MCP supplémentaire n’est
nécessaire au workflow local.
[Documentation OpenAI sur les skills de dépôt](https://developers.openai.com/blog/skills-agents-sdk).

| Besoin | Ressource disponible |
|---|---|
| Python, FastAPI et tests | `noema-python-fastapi` et la suite Pytest du dépôt |
| Revue de sécurité | `noema-security-check`, complété par `uv audit --locked` pour les dépendances Python |
| Flutter natif et accessibilité | `noema-flutter-ui` et l’audit WCAG des exports Stitch, à utiliser pendant les phases mobiles |
| Google Cloud | ADR-009 et documentation officielle Google Cloud. Outils et accès à revalider en phase 07. |

## 4. Protocole de travail par phase (11 étapes)

1. Lire la documentation pertinente.
2. Examiner l'état réel du dépôt.
3. Présenter un plan d'implémentation.
4. Implémenter les fonctionnalités prévues.
5. Exécuter les vérifications et les tests.
6. Corriger les problèmes constatés.
7. Comparer les interfaces aux références Stitch.
8. Effectuer une revue technique.
9. Mettre à jour la documentation.
10. Mettre à jour la progression (`steps.md`, `progress.md`).
11. Proposer les commandes Git appropriées (exécutées par le mainteneur humain).
