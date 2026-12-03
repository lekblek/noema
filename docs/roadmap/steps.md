# Feuille de route granulaire — `steps.md`

Document central de pilotage du projet **Noema**. Chaque tâche atomique suit la [Definition of Done](./definition-of-done.md) et le protocole en 11 étapes décrit dans [agent-workflow.md](../development/agent-workflow.md).

---

## Phase 00 — Initialisation, Audit & Architecture

### Sous-phase 00.1 — Audit graphique et environnement
- [x] **P00-T01 — Auditer les exports Google Stitch**
  - **Objectif** : Lire et analyser intégralement `noema_design_system.md` et les 13 fichiers `code.html` (couleurs, typo, espacements, accessibilité, dépendances externes, incohérences).
  - **Dépendances** : Aucune.
  - **Fichiers concernés** : `design/stitch/**` (lecture seule), `docs/design/stitch-export-audit.md`.
  - **Critères d'acceptation** : Tous les écarts WCAG, URLs temporaires `aida`, dépendances polices et fichiers manquants sont documentés.
  - **Vérifications nécessaires** : Lecture des 14 fichiers Stitch et relecture croisée de `stitch-export-audit.md`.

- [x] **P00-T02 — Inspecter l'environnement de développement et les outils Antigravity**
  - **Objectif** : Relever les versions exactes installées sur Windows (Git, Flutter, Dart, Python, `uv`, FFmpeg/FFprobe, Docker, Java, Android SDK) et auditer les plugins/skills/MCP Antigravity.
  - **Dépendances** : Aucune.
  - **Fichiers concernés** : `docs/development/prerequisites.md`, `docs/development/windows-setup.md`, `docs/development/agent-workflow.md`.
  - **Critères d'acceptation** : Inventaire exact vérifié par commandes système et inspection `.gemini` / Marketplace.
  - **Vérifications nécessaires** : Commandes version et inspection des dossiers locaux exécutées.

### Sous-phase 00.2 — Gouvernance, architecture et documentation
- [x] **P00-T03 — Configurer les règles et skills Antigravity du projet**
  - **Objectif** : Rédiger `AGENTS.md` et les skills projet sous `.agents/skills/` selon `agy-customizations`.
  - **Dépendances** : `P00-T01`, `P00-T02`.
  - **Fichiers concernés** : `AGENTS.md`, `.agents/skills/noema-*/SKILL.md`.
  - **Critères d'acceptation** : Structure conforme au schéma Antigravity, frontmatter YAML valide, aucune configuration fictive.
  - **Vérifications nécessaires** : Relecture des fichiers créés et validation par rapport à `agy-customizations/SKILL.md`.

- [x] **P00-T04 — Produire la documentation produit, design, architecture et ADRs**
  - **Objectif** : Rédiger l'ensemble des documents racine, `docs/product/`, `docs/design/`, `docs/architecture/` et `docs/decisions/`.
  - **Dépendances** : `P00-T01`, `P00-T02`.
  - **Fichiers concernés** : `README.md`, `DESIGN.md`, `CONTRIBUTING.md`, `SECURITY.md`, `CHANGELOG.md`, `.gitignore`, `.env.example`, `docs/product/*`, `docs/design/*`, `docs/architecture/*`, `docs/decisions/*`.
  - **Critères d'acceptation** : Cohérence complète entre vision MVP, design system, contrat API, stockage, streaming et sécurité.
  - **Vérifications nécessaires** : Vérification de présence de tous les fichiers requis et cohérence des liens internes.

- [x] **P00-T05 — Produire la documentation développement, déploiement, roadmap et squelette monorepo**
  - **Objectif** : Rédiger `docs/development/*`, `docs/deployment/*`, `docs/roadmap/*` et préparer les répertoires `mobile/`, `backend/`, `tools/publisher/`, `infra/` sans code d'implémentation prématuré.
  - **Dépendances** : `P00-T04`.
  - **Fichiers concernés** : `docs/development/*`, `docs/deployment/*`, `docs/roadmap/*`, `mobile/README.md`, `backend/README.md`, `tools/publisher/README.md`, `infra/README.md`.
  - **Critères d'acceptation** : Aucune implémentation Flutter/FastAPI démarrée, aucune ressource cloud créée, tous les fichiers demandés présents.
  - **Vérifications nécessaires** : Inventaire complet sur disque et `git status`.

---

## Phase 01 — Backend FastAPI Local & Contrat OpenAPI

Les [preuves de vérification de la phase 01](progress.md#preuves-de-validation) sont consignées dans le suivi de progression.

### Sous-phase 01.1 — Socle Python, configuration et domaine
- [x] **P01-T01 — Initialiser le projet Python `backend/` avec `uv`**
  - **Objectif** : Créer `pyproject.toml`, configurer FastAPI, Pydantic v2, Uvicorn, Ruff, Pyright et Pytest via `uv`.
  - **Dépendances** : `P00-T05`.
  - **Fichiers concernés** : `backend/pyproject.toml`, `backend/uv.lock`, `backend/app/__init__.py`.
  - **Critères d'acceptation** : Environnement virtuel résolu via `uv sync`, outils lint/type/test exécutables.
  - **Vérifications nécessaires** : `uv run ruff --version`, `uv run pyright --version`, `uv run pytest --version`.

- [x] **P01-T02 — Implémenter `app/core/` (configuration, logging structuré, sécurité HTTP, erreurs)**
  - **Objectif** : Mettre en place `Settings` (Pydantic BaseSettings), logging corrélé par `X-Request-ID`, en-têtes sécurité et gestionnaire global `NoemaError`.
  - **Dépendances** : `P01-T01`.
  - **Fichiers concernés** : `backend/app/core/config.py`, `backend/app/core/logging.py`, `backend/app/core/errors.py`, `backend/app/core/security.py`, `backend/tests/test_errors.py`.
  - **Critères d'acceptation** : Toute exception domaine ou 422/500 retourne le format JSON unifié sans fuite de stack trace.
  - **Vérifications nécessaires** : `uv run ruff check .`, `uv run pyright`, `uv run pytest tests/test_errors.py`.

- [x] **P01-T03 — Implémenter les modèles de domaine et schémas API `/v1/`**
  - **Objectif** : Définir `Episode`, `Theme`, `EditorialQuote` et les schémas `SanctuaryResponse`, `EpisodeListResponse`, `EpisodeDetailResponse`, `ThemeListResponse`, `SearchResponse`.
  - **Dépendances** : `P01-T02`.
  - **Fichiers concernés** : `backend/app/catalog/domain.py`, `backend/app/catalog/schemas.py`, `backend/tests/test_schemas.py`.
  - **Critères d'acceptation** : Validation stricte des champs, contraintes sur durées/slugs/pagination conformes à `api-design.md`.
  - **Vérifications nécessaires** : `uv run pyright`, `uv run pytest tests/test_schemas.py`.

### Sous-phase 01.2 — Stockage local, streaming Range et endpoints REST
- [x] **P01-T04 — Implémenter `CatalogRepository` et `LocalJsonCatalogRepository`**
  - **Objectif** : Créer l'interface abstraite et le dépôt lisant `./data/local/catalog.json` avec écriture atomique et tolérance aux lectures concurrentes.
  - **Dépendances** : `P01-T03`.
  - **Fichiers concernés** : `backend/app/catalog/repository.py`, `backend/app/catalog/local_repo.py`, `backend/tests/test_local_repo.py`.
  - **Critères d'acceptation** : Lecture fiable des thèmes, citations et épisodes publiés ; filtrage des brouillons (`draft`) hors exposition publique.
  - **Vérifications nécessaires** : `uv run pytest tests/test_local_repo.py`.

- [x] **P01-T05 — Implémenter `MediaStorage`, `LocalMediaStorage` et le routeur `/media` avec HTTP `Range`**
  - **Objectif** : Exposer les fichiers audio et couvertures locaux sous `/media/{path:path}` avec protection anti-path-traversal et support `206 Partial Content`.
  - **Dépendances** : `P01-T02`.
  - **Fichiers concernés** : `backend/app/media/storage.py`, `backend/app/media/local_storage.py`, `backend/app/media/router.py`, `backend/tests/test_media_range.py`.
  - **Critères d'acceptation** : Requête `Range: bytes=0-1023` retourne `206` + `Content-Range` + `Accept-Ranges: bytes` ; tentative `../` rejetée en `400`/`404`.
  - **Vérifications nécessaires** : `uv run pytest tests/test_media_range.py`.

- [x] **P01-T06 — Implémenter `CatalogService` et les routeurs `/v1/*` et `/health/*`**
  - **Objectif** : Exposer `/health/live`, `/health/ready`, `/v1/sanctuary`, `/v1/episodes`, `/v1/episodes/{slug}`, `/v1/themes`, `/v1/search` et OpenAPI.
  - **Dépendances** : `P01-T04`, `P01-T05`.
  - **Fichiers concernés** : `backend/app/catalog/service.py`, `backend/app/catalog/router.py`, `backend/app/health/router.py`, `backend/app/main.py`, `backend/tests/test_api_v1.py`.
  - **Critères d'acceptation** : Recherche insensible aux accents/casse, pagination bornée, compteurs de thèmes exacts, contrat OpenAPI exportable.
  - **Vérifications nécessaires** : `uv run ruff check .`, `uv run ruff format --check .`, `uv run pyright`, `uv run pytest`.

---

## Phase 02 — Outil CLI de Publication Privée (`tools/publisher`)

Consulter les [preuves de vérification de la phase 02](progress.md#preuves-de-validation-de-la-phase-02).

### Sous-phase 02.1 — Validation et pipeline média FFmpeg / Pillow
- [x] **P02-T01 — Initialiser le package `tools/publisher/` avec `uv`**
  - **Objectif** : Configurer `pyproject.toml`, CLI (`typer` ou `click`), `pydantic`, `pyyaml`, `pillow`, dépendances dev Ruff/Pyright/Pytest.
  - **Dépendances** : `P01-T03`.
  - **Fichiers concernés** : `tools/publisher/pyproject.toml`, `tools/publisher/uv.lock`, `tools/publisher/publisher/__init__.py`.
  - **Critères d'acceptation** : Commande `uv run noema-publish --help` fonctionnelle.
  - **Vérifications nécessaires** : `uv run noema-publish --help`.

- [x] **P02-T02 — Implémenter la validation des métadonnées et fichiers sources**
  - **Objectif** : Valider `episode.yaml`/`json`, vérifier magic bytes audio et image, tailles max, unicité slug et existence thème.
  - **Dépendances** : `P02-T01`.
  - **Fichiers concernés** : `tools/publisher/publisher/validator.py`, `tools/publisher/tests/test_validator.py`.
  - **Critères d'acceptation** : Rejet explicite de tout fichier corrompu, extension trompeuse ou métadonnée invalide.
  - **Vérifications nécessaires** : `uv run pytest tests/test_validator.py`.

- [x] **P02-T03 — Implémenter le pipeline FFprobe / FFmpeg et Pillow**
  - **Objectif** : Inspecter l'audio (`ffprobe`), normaliser EBU R128 `-16 LUFS` et transcoder en `.m4a` AAC-LC `128k` `-movflags +faststart`, puis optimiser la couverture en WebP `800×800px` sans EXIF.
  - **Dépendances** : `P02-T02`.
  - **Fichiers concernés** : `tools/publisher/publisher/audio_processor.py`, `tools/publisher/publisher/image_processor.py`, `tools/publisher/tests/test_media_processing.py`.
  - **Critères d'acceptation** : Tests réels avec audio généré par `ffmpeg -f lavfi -i sine=...` prouvant durée exacte, codec `aac`, présence `faststart` et couverture `800×800` sans EXIF.
  - **Vérifications nécessaires** : `uv run pytest tests/test_media_processing.py`.

### Sous-phase 02.2 — Publication atomique et jeu de données local
- [x] **P02-T04 — Implémenter les commandes `validate`, `publish` (avec `--dry-run`) et `seed-themes`**
  - **Objectif** : Publier atomiquement vers `LocalMediaStorage` + `LocalJsonCatalogRepository` avec rollback des fichiers en cas d'échec.
  - **Dépendances** : `P02-T03`, `P01-T04`, `P01-T05`.
  - **Fichiers concernés** : `tools/publisher/publisher/cli.py`, `tools/publisher/publisher/pipeline.py`, `tools/publisher/tests/test_publish_e2e.py`.
  - **Critères d'acceptation** : `--dry-run` ne modifie rien ; `publish` rend l'épisode immédiatement consultable via l'API `/v1/episodes`.
  - **Vérifications nécessaires** : `uv run ruff check .`, `uv run pyright`, `uv run pytest`.

- [x] **P02-T05 — Créer un jeu de données de démonstration local (`data/seed/`)**
  - **Objectif** : Générer 4 thèmes, 1 citation et 5 épisodes d'exemple (audio synthétique libre + couvertures géométriques locales inspirées de la palette Noema) pour développement et QA sans URL externe `aida`.
  - **Dépendances** : `P02-T04`.
  - **Fichiers concernés** : `data/seed/themes.yaml`, `data/seed/episodes/*`, script de seed documenté.
  - **Critères d'acceptation** : Catalogue local peuplé en une commande et servable par `backend/` avec streaming `Range` fonctionnel.
  - **Vérifications nécessaires** : Exécution `seed-themes` + `publish` + requêtes `curl`/`Invoke-RestMethod` sur `/v1/sanctuary` et `/media/...`.

---

## Phase 02.5 — Audit et consolidation des fondations

- [x] **P025-T01 — Revoir le périmètre, les ADR et Stitch**
  - **Dépendances** : `P00-T01` à `P00-T05`.
  - **Acceptation** : décisions, références, limites et travail mobile cible identifiés.
  - **Preuve** : revues documentaire et architecturale et inventaire.

- [x] **P025-T02 — Consolider Backend et contrat HTTP**
  - **Dépendances** : `P01-T01` à `P01-T06`.
  - **Acceptation** : catalogue et médias cohérents, installation hors checkout et contrat versionné vérifiés.
  - **Preuve** : tests API, tests catalogue, contrôle de la roue et recette locale.

- [x] **P025-T03 — Consolider le publisher et sa reprise**
  - **Dépendances** : `P02-T01` à `P02-T05`.
  - **Acceptation** : entrées isolées, résultat transactionnel vérifiable et commandes éditoriales reproductibles.
  - **Preuve** : tests CLI, médias, rollback, reprise et concurrence.

- [x] **P025-T04 — Vérifier sécurité, portabilité et performance**
  - **Dépendances** : `P025-T02`, `P025-T03`.
  - **Acceptation** : contrôles et benchmarks exécutés, limites et risques résiduels explicités.
  - **Preuve** : audits, résultats de couverture, recettes Windows/Linux et mesures synthétiques.

- [x] **P025-T05 — Finaliser la documentation et transmettre la phase 03**
  - **Dépendances** : `P025-T01` à `P025-T04`.
  - **Acceptation** : registre tracé, procédure de reprise vérifiée, contrat et actifs de référence identifiés.
  - **Preuve** : [rapport d’audit](../audits/phase-02.5/final-report.md) et [passation Flutter](../development/phase-03-handoff.md).

---

## Phase 03 — Socle Mobile Flutter & Design System

### Sous-phase 03.1 — Initialisation Flutter et ressources
- [x] **P03-T01 — Initialiser le projet Flutter dans `mobile/`**
  - **Objectif** : Créer le squelette Flutter (`flutter create`), configurer `pubspec.yaml` (Riverpod, GoRouter, Dio, Freezed, `cached_network_image`, `material_symbols_icons`, `share_plus`, `package_info_plus`, `shared_preferences`, `drift`), `analysis_options.yaml` strict et l'arborescence feature-first.
  - **Dépendances** : `P00-T05`, `P025-T05`.
  - **Fichiers concernés** : `mobile/pubspec.yaml`, `mobile/pubspec.lock`, `mobile/analysis_options.yaml`, `mobile/lib/**`.
  - **Critères d'acceptation** : `flutter analyze` et `flutter test` passent à zéro erreur sur le squelette.
  - **Vérifications nécessaires** : `flutter analyze`, `flutter test`.
  - **Preuve** : [Analyse, compilation et démarrage Android](../audits/phase-03/validation-evidence.md).

- [x] **P03-T02 — Embarquer les polices typographiques et fallback visuels**
  - **Objectif** : Ajouter les fichiers `.ttf` locaux (`Playfair`, `Poppins`, `Source Code Pro` sous licence SIL OFL 1.1) et l'asset de couverture fallback dans `mobile/assets/` et `pubspec.yaml`.
  - **Dépendances** : `P03-T01`.
  - **Fichiers concernés** : `mobile/assets/fonts/*`, `mobile/assets/images/*`, `mobile/pubspec.yaml`.
  - **Critères d'acceptation** : Polices rendues hors-ligne dans les tests widget/golden. Les actifs locaux sont accompagnés de leurs licences et de leur provenance. Les substitutions cartographiées dans la passation couvrent les actifs distants.
  - **Vérifications nécessaires** : Chargement des polices dans les golden tests et contrôle des ressources hors connexion.
  - **Preuve** : [Provenance et empreintes](../audits/phase-03/asset-provenance.md), [démarrage hors connexion](../audits/phase-03/visual-review.md#captures-android).

### Sous-phase 03.2 — Thème Material 3 et composants partagés
- [x] **P03-T03 — Implémenter les jetons de design et `NoemaTheme` (Sombre & Clair)**
  - **Objectif** : Traduire tous les jetons `colors`, `typography` (`tabularFigures`), `spacing`, `radii` et `motion` avec correctif WCAG AA en thème clair (`onSurfaceVariant`/`secondary` sur 12px).
  - **Dépendances** : `P03-T02`.
  - **Fichiers concernés** : `mobile/lib/core/theme/noema_colors.dart`, `mobile/lib/core/theme/noema_typography.dart`, `mobile/lib/core/theme/noema_tokens.dart`, `mobile/lib/core/theme/noema_theme.dart`, `mobile/test/core/theme/noema_theme_test.dart`.
  - **Critères d'acceptation** : Tous les tokens correspondent exactement à `docs/design/design-tokens.md` ; ratios de contraste testés unitairement (`>= 4.5:1`).
  - **Vérifications nécessaires** : `flutter test test/core/theme/noema_theme_test.dart`.
  - **Preuve** : [Jetons et ratios de contraste](../audits/phase-03/validation-evidence.md#ratios-calculés).

- [x] **P03-T04 — Implémenter les composants réutilisables et l'emblème vectoriel**
  - **Objectif** : Créer `NoemaEmblemPainter`, `NoemaAppBar`, `NoemaPrimaryButton`, `NoemaSecondaryButton`, `NoemaIconButton` (`>= 48×48dp`), `EpisodeListCard`, `FeaturedEpisodeCard`, `ThemeCategoryCard`, `EditorialQuoteBlock`, `NoemaSearchBar`, `NoemaSkeletonCard`, `NoemaEmptyState`, `NoemaErrorState`.
  - **Dépendances** : `P03-T03`.
  - **Fichiers concernés** : `mobile/lib/core/widgets/*.dart`, `mobile/test/core/widgets/*.dart`.
  - **Critères d'acceptation** : Chaque composant respecte `>= 48dp`, supporte `textScaler = 2.0`, `disableAnimationsOf` et possède des tests widget + golden (sombre & clair).
  - **Vérifications nécessaires** : `flutter analyze`, `flutter test test/core/widgets/`.
  - **Preuve** : [Matrice et revue des composants](../audits/phase-03/final-report.md#traçabilité), [captures Android](../audits/phase-03/visual-review.md#captures-android).

---

## Phase 04 — Écrans Éditoriaux, Navigation, Réseau & Cache

### Sous-phase 04.1 — Réseau, modèles, cache SQLite et navigation
- [ ] **P04-T01 — Implémenter les modèles Freezed, client Dio et gestion `AppFailure`**
  - **Objectif** : Créer les DTOs (`EpisodeDto`, `ThemeDto`, `SanctuaryDto`, `SearchResultDto`), client Dio avec `EnvConfig`, timeouts et mapping d'erreurs.
  - **Dépendances** : `P03-T01`, `P01-T06`.
  - **Fichiers concernés** : `mobile/lib/core/config/env_config.dart`, `mobile/lib/core/network/*.dart`, `mobile/lib/core/errors/app_failure.dart`, `mobile/test/core/network/*.dart`.
  - **Critères d'acceptation** : Sérialisation et pagination alignées sur OpenAPI, revalidation `304` sans corps, gestion de `422`, `429`, `5xx`, délais et perte réseau.
  - **Vérifications nécessaires** : `dart run build_runner build --delete-conflicting-outputs`, `flutter test test/core/network/`.

- [ ] **P04-T02 — Implémenter la persistance locale Drift (`cached_episodes`, `playback_progress`) et `SettingsRepository`**
  - **Objectif** : Créer la base SQLite Drift et les préférences `SharedPreferences` (thème sombre par défaut, vitesse par défaut, lecture continue, dernier épisode).
  - **Dépendances** : `P04-T01`.
  - **Fichiers concernés** : `mobile/lib/core/storage/*.dart`, `mobile/lib/features/settings/data/*.dart`, `mobile/test/core/storage/*.dart`.
  - **Critères d'acceptation** : Lecture/écriture vérifiées sur base Drift en mémoire ; bascule thème persistée.
  - **Vérifications nécessaires** : `flutter test test/core/storage/`.

- [ ] **P04-T03 — Configurer `GoRouter` (`StatefulShellRoute` 3 onglets) et écran Splash**
  - **Objectif** : Câbler les routes `/splash`, `/sanctuary`, `/catalogue`, `/themes`, `/search`, `/episodes/:slug`, `/player`, `/settings`, `/settings/about` et l'écran Splash.
  - **Dépendances** : `P03-T04`, `P04-T02`.
  - **Fichiers concernés** : `mobile/lib/core/router/app_router.dart`, `mobile/lib/features/splash/*.dart`, `mobile/lib/core/widgets/noema_shell.dart`.
  - **Critères d'acceptation** : Navigation fluide entre les 3 onglets avec préservation d'état et deep links fonctionnels.
  - **Vérifications nécessaires** : `flutter test test/core/router/`.

### Sous-phase 04.2 — Écrans éditoriaux et paramètres
- [ ] **P04-T04 — Implémenter les écrans *Sanctuaire* (clair/sombre), *Catalogue* et *Thèmes***
  - **Objectif** : Connecter les écrans aux providers Riverpod + cache hors-ligne, filtrage par thème, états chargement (SCR-10) et erreur réseau (SCR-12).
  - **Dépendances** : `P04-T03`.
  - **Fichiers concernés** : `mobile/lib/features/sanctuary/**`, `mobile/lib/features/catalogue/**`, `mobile/lib/features/themes/**`.
  - **Critères d'acceptation** : Fidélité visuelle aux maquettes Stitch, navigation *Thèmes → Catalogue filtré*, consultation hors-ligne depuis cache Drift.
  - **Vérifications nécessaires** : `flutter test` (tests widget + golden sombre & clair).

- [ ] **P04-T05 — Implémenter *Recherche* (avec état vide), *Détails de l'épisode*, *Paramètres* et *À propos***
  - **Objectif** : Recherche avec debounce + notions liées + SCR-11, fiche épisode complète avec progression locale affichée et partage, paramètres interactifs et page À propos dynamique.
  - **Dépendances** : `P04-T04`.
  - **Fichiers concernés** : `mobile/lib/features/search/**`, `mobile/lib/features/episode_detail/**`, `mobile/lib/features/settings/**`.
  - **Critères d'acceptation** : Tous les réglages persistent ; partage natif invoqué ; aucun lien QA Stitch présent.
  - **Vérifications nécessaires** : `flutter analyze`, `flutter test`.

---

## Phase 05 — Lecteur Audio, Arrière-plan, Contrôles Natifs & Reprise Locale

### Sous-phase 05.1 — Moteur audio et intégration OS
- [ ] **P05-T01 — Configurer Android et iOS pour la lecture audio en arrière-plan**
  - **Objectif** : Mettre à jour `AndroidManifest.xml` (`FOREGROUND_SERVICE`, `FOREGROUND_SERVICE_MEDIA_PLAYBACK`, `WAKE_LOCK`, `AudioServiceActivity`) et `ios/Runner/Info.plist` (`UIBackgroundModes: audio`).
  - **Dépendances** : `P03-T01`.
  - **Fichiers concernés** : `mobile/android/app/src/main/AndroidManifest.xml`, `mobile/ios/Runner/Info.plist`.
  - **Critères d'acceptation** : Configuration conforme à la documentation officielle `audio_service` / `just_audio`.
  - **Vérifications nécessaires** : `flutter build apk --debug` réussi sur Android.

- [ ] **P05-T02 — Implémenter `NoemaAudioHandler` (`just_audio` + `audio_service` + `audio_session`)**
  - **Objectif** : Gérer initialisation `AudioSession`, `MediaItem` (pochette, titre, intervenant, durée), streaming `Range`, Play/Pause, Seek, `-15s`, `+30s`, vitesse `0.8×`–`2.0×`, interruptions et fin d'épisode.
  - **Dépendances** : `P05-T01`, `P04-T02`.
  - **Fichiers concernés** : `mobile/lib/features/player/data/noema_audio_handler.dart`, `mobile/lib/features/player/application/audio_controller.dart`, `mobile/test/features/player/audio_controller_test.dart`.
  - **Critères d'acceptation** : Transition propre entre les 5 états (lecture, pause, tampon, indisponible, terminé) ; respect du réglage *Lecture continue*.
  - **Vérifications nécessaires** : `flutter test test/features/player/`.

- [ ] **P05-T03 — Implémenter la sauvegarde automatique de la progression locale et reprise au démarrage**
  - **Objectif** : Persister `position_ms` toutes les 5 s en lecture, lors de pause/seek/arrêt, restaurer la position à l'ouverture d'un épisode et recharger le dernier épisode actif dans le mini-lecteur.
  - **Dépendances** : `P05-T02`.
  - **Fichiers concernés** : `mobile/lib/features/player/application/progress_sync.dart`, `mobile/test/features/player/progress_sync_test.dart`.
  - **Critères d'acceptation** : Redémarrer l'app restaure l'épisode et sa position exacte sans requête réseau bloquante.
  - **Vérifications nécessaires** : `flutter test test/features/player/progress_sync_test.dart`.

### Sous-phase 05.2 — UI Lecteur plein écran et Mini-lecteur persistant
- [ ] **P05-T04 — Implémenter le `MiniPlayerBar` persistant et le `AudioPlayerScreen` complet**
  - **Objectif** : Reconstruire fidèlement `noema_lecteur_audio` et le mini-lecteur persistant (avec mention d'état textuelle systématique, bannière erreur + *Réessayer*, sélecteur vitesse, bouton partage, sans barre QA).
  - **Dépendances** : `P05-T03`, `P04-T05`.
  - **Fichiers concernés** : `mobile/lib/features/player/presentation/*.dart`, `mobile/lib/core/widgets/mini_player_bar.dart`, `mobile/test/features/player/player_ui_test.dart`.
  - **Critères d'acceptation** : Aucune superposition liste/mini-lecteur ; golden tests des états lecture, tampon, indisponible et terminé validés en thèmes sombre et clair.
  - **Vérifications nécessaires** : `flutter analyze`, `flutter test`.

---

## Phase 06 — Qualité, Accessibilité, Sécurité & Tests E2E

- [ ] **P06-T01 — Audit complet d'accessibilité WCAG 2.2 AA**
  - **Objectif** : Vérifier programmatiquement (`SemanticsTester`, `androidAccessibilityGuideline`, `textContrastGuideline`, `labeledTapTargetGuideline`) chaque écran en thèmes sombre et clair et sous `textScaler = 2.0`.
  - **Dépendances** : `P05-T04`.
  - **Fichiers concernés** : `mobile/test/accessibility/wcag_audit_test.dart`.
  - **Critères d'acceptation** : Zéro violation `textContrastGuideline` ou `tapTargetGuideline` (cibles `>= 48×48dp`).
  - **Vérifications nécessaires** : `flutter test test/accessibility/`.

- [ ] **P06-T02 — Écrire et exécuter les tests d'intégration bout-en-bout (`integration_test`)**
  - **Objectif** : Valider le parcours complet sur émulateur Android connecté au backend local (Sanctuaire → Catalogue/Thèmes → Recherche → Détails → Lecture/Pause/Seek/Vitesse → Reprise → Paramètres thème).
  - **Dépendances** : `P06-T01`.
  - **Fichiers concernés** : `mobile/integration_test/app_e2e_test.dart`.
  - **Critères d'acceptation** : Tous les scénarios E2E passent contre le serveur local réel.
  - **Vérifications nécessaires** : `flutter test integration_test/app_e2e_test.dart`.

- [ ] **P06-T03 — Audit sécurité, performance et revue visuelle comparative Stitch**
  - **Objectif** : Exécuter checklist `noema-security-check`, vérifier absence de PII/tracking/cleartext en release, profiler le scroll et comparer captures émulateur aux `design/stitch/*/code.html`.
  - **Dépendances** : `P06-T02`.
  - **Fichiers concernés** : `docs/design/visual-validation.md` (rapport comparatif).
  - **Critères d'acceptation** : Aucun écart bloquant sécurité, perf 60fps stable, conformité visuelle validée.
  - **Vérifications nécessaires** : Rapport d'audit consigné + gates backend et mobile 100 % verts.

---

## Phase 07 — Infrastructure Cloud, Docker & CI/CD

> **Prérequis bloquant** : validation explicite de l'utilisateur avant création de toute ressource Google Cloud ou Firebase facturable.

- [ ] **P07-T01 — Dockeriser le backend FastAPI et valider en local**
  - **Objectif** : Rédiger `backend/Dockerfile`, `.dockerignore` et `infra/docker-compose.yml` (utilisateur non-root, `uv sync --frozen`).
  - **Dépendances** : `P01-T06`.
  - **Fichiers concernés** : `backend/Dockerfile`, `backend/.dockerignore`, `infra/docker-compose.yml`.
  - **Critères d'acceptation** : Image construite et testée localement (`/health/ready` et `/v1/sanctuary` OK).
  - **Vérifications nécessaires** : `docker build` + test HTTP sur conteneur local.

- [ ] **P07-T02 — Implémenter les adaptateurs Cloud (`FirestoreCatalogRepository` et `GcsMediaStorage`)**
  - **Objectif** : Ajouter les implémentations GCP dans `backend/` et `tools/publisher/` avec tests unitaires mockés / émulateur.
  - **Dépendances** : `P01-T06`, `P02-T04`.
  - **Fichiers concernés** : `backend/app/catalog/firestore_repo.py`, `backend/app/media/gcs_storage.py`, `backend/tests/test_gcp_adapters.py`.
  - **Critères d'acceptation** : Sélection dynamique par `CATALOG_BACKEND` / `MEDIA_STORAGE_BACKEND` ; URLs directes GCS retournées.
  - **Vérifications nécessaires** : `uv run pyright`, `uv run pytest`.

- [ ] **P07-T03 — Mettre en place les workflows GitHub Actions CI**
  - **Objectif** : Créer `backend-ci.yml` et `mobile-ci.yml` (et `deploy-cloud.yml` manuel).
  - **Dépendances** : `P07-T01`, `P06-T02`.
  - **Fichiers concernés** : `.github/workflows/backend-ci.yml`, `.github/workflows/mobile-ci.yml`, `.github/workflows/deploy-cloud.yml`.
  - **Critères d'acceptation** : Workflows valides exécutant toutes les quality gates automatiquement.
  - **Vérifications nécessaires** : Validation YAML et exécution sur PR/branche.

- [ ] **P07-T04 — Provisionner l'infrastructure GCP & Firebase (avec accord utilisateur)**
  - **Objectif** : Créer projet/buckets GCS, Firestore, Artifact Registry, Secret Manager, comptes de service moindre privilège, budget alerts, projet Firebase Crashlytics & App Distribution, puis déployer Cloud Run staging.
  - **Dépendances** : `P07-T02`, `P07-T03`, accord explicite utilisateur.
  - **Fichiers concernés** : `infra/gcp/*`, `docs/deployment/google-cloud.md`.
  - **Critères d'acceptation** : API staging en HTTPS avec limites d’abus vérifiées, droits de publication distincts et exercice de restauration réussi. Médias servis directement depuis GCS avec `Range`, événement de test reçu par Crashlytics.
  - **Vérifications nécessaires** : Sondes HTTP staging + vérification Cloud Logging.

---

## Phase 08 — Préparation Release Android & iOS

- [ ] **P08-T01 — Configurer Firebase Crashlytics (staging/prod uniquement) dans Flutter**
  - **Objectif** : Intégrer `firebase_core` et `firebase_crashlytics` conditionnellement hors mode local, sans Firebase Analytics.
  - **Dépendances** : `P07-T04`.
  - **Fichiers concernés** : `mobile/lib/main.dart`, configs Android/iOS Firebase.
  - **Critères d'acceptation** : Aucune dépendance analytics comportementale ; crash test remonté en staging.
  - **Vérifications nécessaires** : `flutter analyze`, `flutter test`.

- [ ] **P08-T02 — Configurer la signature Android, les icônes adaptatives et les métadonnées store**
  - **Objectif** : Générer icône applicative Noema, splash natif, configurer R8/obfuscation et build `.aab` / `.apk`.
  - **Dépendances** : `P08-T01`.
  - **Fichiers concernés** : `mobile/android/**`, `mobile/pubspec.yaml`.
  - **Critères d'acceptation** : `flutter build appbundle --release` sans erreur.
  - **Vérifications nécessaires** : Installation et smoke test de l'APK release sur appareil/émulateur.

- [ ] **P08-T03 — Configurer le build iOS (CI macOS) et distribuer via Firebase App Distribution**
  - **Objectif** : Valider build iOS (`flutter build ipa` sur runner macOS), publier la pré-release Android/iOS sur Firebase App Distribution et exécuter la recette finale MVP.
  - **Dépendances** : `P08-T02`, `P07-T03`.
  - **Fichiers concernés** : `.github/workflows/mobile-distribute.yml`, `mobile/ios/**`, `CHANGELOG.md`.
  - **Critères d'acceptation** : Tous les critères de [acceptance-criteria.md](../product/acceptance-criteria.md) validés en conditions réelles staging/pré-prod.
  - **Vérifications nécessaires** : Recette manuelle signée + tag `v1.0.0-rc.1`.
