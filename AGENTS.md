# AGENTS.md — Règles d'ingénierie Noema

Ce fichier régit le comportement de tout agent intervenant dans le dépôt **Noema**. Il complète les instructions de Codex et d'Antigravity et s'applique à l'ensemble du monorepo.

## 1. Identité et périmètre produit

- **Produit** : Noema — *Écouter. Penser. Questionner.* (podcasts et réflexions philosophiques).
- **Interdictions strictes du MVP** : ne jamais implémenter de comptes utilisateurs, d'authentification publique, de profils, de paiements, de publicité, de trackers analytiques comportementaux, de commentaires, de notation sociale ou de publication communautaire.
- **Langue de l'interface** : français, ton contemplatif, précis et littéraire, casse de phrase (*Sentence case*), sans anglicismes marketing ni points d'exclamation superflus.

## 2. Règles graphiques obligatoires

- **Source de vérité** : `design/stitch/noema_design_system.md`, les 13 écrans `design/stitch/*/code.html`, `DESIGN.md` et `docs/design/`.
- **Intégrité des exports** : ne jamais modifier les fichiers dans `design/stitch/`.
- **Rendu natif** : ne jamais utiliser de `WebView` ni embarquer le HTML/CSS de Stitch en production. Tout est reconstruit avec des widgets Flutter natifs Material 3 personnalisés.
- **Fidélité et corrections** : respecter les couleurs tonales (obsidienne `#121412`, sauge `#2E4035` / `#B7CCBD`, sable `#6E5B3F` / `#DCC3A0`, ivoire `#FAF9F5`), les polices (`Playfair`, `Poppins`, `Source Code Pro`), sans `BackdropFilter`, tout en corrigeant les écarts d'accessibilité documentés dans `docs/design/stitch-export-audit.md` (cibles tactiles >= `48×48dp`, contraste >= `4.5:1` en thème clair).
- **Actifs externes** : ne jamais utiliser les URLs `lh3.googleusercontent.com/aida/...` des exports Stitch en production.

## 3. Discipline d'architecture

- **Monorepo** : `mobile/` (Flutter feature-first), `backend/` (FastAPI monolithe modulaire), `tools/publisher/` (CLI Python privé), `infra/` (Docker / Cloud), `docs/` (documentation).
- **Abstractions pragmatiques** :
  - `CatalogRepository` (JSON/SQLite local en dev, Firestore en prod).
  - `MediaStorage` (disque local en dev avec streaming HTTP `Range`, GCS en prod avec distribution directe des médias).
- **Pas de surarchitecture** : pas de microservices, pas de CQRS/Event Sourcing, pas d'abstractions spéculatives.
- **Local d'abord** : toute fonctionnalité doit fonctionner 100 % en local avant tout déploiement cloud.
- **Zéro ressource cloud sans autorisation** : ne jamais créer, provisionner ou modifier de ressource cloud payante sans accord explicite de l'utilisateur.

## 4. Standards techniques

### Flutter / Dart (`mobile/`)
- Architecture feature-first (`core/`, `features/`), Riverpod pour la gestion d'état, GoRouter pour la navigation, Dio pour HTTP, Freezed pour les modèles immuables.
- Audio : `just_audio` + `audio_service` + `audio_session`.
- Accessibilité : `Semantics`, support `MediaQuery.textScalerOf`, `MediaQuery.disableAnimationsOf`, cibles tactiles >= `48×48dp`.
- Qualité : `flutter analyze` sans avertissement, `dart format --output=none --set-exit-if-changed`, `flutter test`.

### Python / FastAPI (`backend/`, `tools/publisher/`)
- Gestionnaire de paquets : **`uv` exclusivement** (jamais `pip install` global).
- Typage strict (Pydantic v2, annotations complètes vérifiées par **Pyright**).
- Linting et formatage : **Ruff** (`ruff check`, `ruff format --check`).
- Tests : **Pytest** avec couverture des endpoints, schémas, gestion d'erreurs et cas limites.
- Traitement média : **FFmpeg / FFprobe** via sous-processus sécurisés (liste d'arguments, jamais `shell=True`, validation stricte des chemins et signatures de fichiers).

## 5. Sécurité et intégrité

- Aucun secret, clé API, token ou fichier `.env` réel ne doit être commité.
- Les entrées utilisateur et CLI (requêtes de recherche, identifiants d'épisodes, chemins de fichiers audio/images) doivent être validées et assainies (protection contre path traversal, injection, MIME spoofing).
- En production, l'API publique est en lecture seule ; la publication se fait uniquement hors exposition publique via le CLI privé et des identifiants dédiés.

## 6. Protocole d'exécution d'une phase

Pour toute phase de `docs/roadmap/steps.md`, appliquer strictement la boucle en 11 étapes décrite dans `docs/development/agent-workflow.md` :
1. Lire la documentation pertinente.
2. Examiner l'état réel du dépôt.
3. Présenter un plan d'implémentation.
4. Implémenter les fonctionnalités prévues.
5. Exécuter les vérifications et les tests.
6. Corriger les problèmes constatés.
7. Comparer les interfaces aux références Stitch.
8. Effectuer une revue technique.
9. Mettre à jour la documentation.
10. Mettre à jour `docs/roadmap/steps.md` et `docs/roadmap/progress.md`.
11. Proposer les commandes Git appropriées **sans jamais exécuter** `git commit`, `git push` ou toute opération modifiant l'historique sans autorisation.

## 7. Preuves et honnêteté technique

- Ne jamais marquer une tâche comme terminée (`[x]`) sans preuve vérifiée (commande exécutée après la dernière modification).
- Ne jamais inventer de résultat de test, de version de paquet ou de comportement non observé.
- Relier une correction de contrat ou d’invariant à un test, à sa documentation de référence et à une preuve exécutée. Consulter les notes officielles avant de modifier une dépendance.
- Isoler les recettes qui écrivent dans le catalogue ou le stockage. Employer des données synthétiques dans un répertoire temporaire et un serveur lié à la boucle locale.
