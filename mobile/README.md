# Mobile (`mobile/`)

Application mobile **Noema** construite avec **Flutter** et **Dart** (architecture feature-first).

> **Statut Phase 00** : répertoire réservé. L'initialisation du projet Flutter (`flutter create`, `pubspec.yaml`, thème, routage, lecteur audio) débute en **Phase 03** selon [docs/roadmap/steps.md](../docs/roadmap/steps.md).

## Architecture prévue

- `lib/core/` : thème Material 3 personnalisé (`AppTheme`, `NoemaColors`, `NoemaTypography`), client Dio, persistance locale, routeur GoRouter, gestion d'erreurs.
- `lib/features/sanctuary/` : écran d'accueil éditorial (*Sanctuaire*).
- `lib/features/catalogue/` : catalogue filtrable et liste d'épisodes.
- `lib/features/themes/` : thèmes et disciplines philosophiques.
- `lib/features/search/` : recherche d'épisodes et notions.
- `lib/features/episode_detail/` : fiche détaillée et partage.
- `lib/features/player/` : `just_audio` + `audio_service` + `audio_session`, lecteur plein écran et mini-lecteur persistant.
- `lib/features/settings/` : thème clair/sombre, vitesse par défaut, lecture continue, page *À propos*.
