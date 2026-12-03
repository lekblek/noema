# Architecture Mobile (Flutter)

## 1. Organisation feature-first

```text
mobile/lib/
├── main.dart
├── app.dart                         # MaterialApp.router, ThemeMode, Localizations
├── core/
│   ├── config/                      # EnvConfig (--dart-define), constantes
│   ├── theme/                       # NoemaTheme, NoemaColors, NoemaTypography, Spacing, Radii
│   ├── router/                      # GoRouter + StatefulShellRoute + transition /player
│   ├── network/                     # Dio client, intercepteurs timeout/retry/erreur
│   ├── storage/                     # Base Drift (épisodes en cache + progression), SharedPreferences
│   ├── errors/                      # AppFailure (sealed class Freezed), mapping erreurs réseau/audio
│   └── widgets/                     # Composants partagés (NoemaAppBar, MiniPlayerBar, NoemaButtons, States)
└── features/
    ├── splash/                      # SCR-01 initialisation
    ├── sanctuary/                   # SCR-02 accueil éditorial
    ├── catalogue/                   # SCR-03 liste & filtres thèmes
    ├── themes/                      # SCR-04 disciplines philosophiques
    ├── search/                      # SCR-05 recherche & notions liées
    ├── episode_detail/              # SCR-06 détails, reprise, partage
    ├── player/                      # SCR-07 AudioHandler, AudioController, lecteur plein écran
    └── settings/                    # SCR-08 & SCR-09 paramètres et À propos
```

## 2. Gestion d'état (Riverpod)

- **Séparation claire** :
  - `AsyncNotifier` / `FutureProvider` pour les données distantes avec repli automatique sur le cache Drift si hors-ligne.
  - `Notifier` synchrone pour les préférences (`themeMode`, `defaultPlaybackSpeed`, `continuousPlay`).
  - `StreamProvider` / `Notifier` dédié pour l'état temps réel du lecteur (`PlaybackViewState` : statut, position, durée, tampon, vitesse, épisode actif).
- **Modèles immuables** : `Freezed` + `json_serializable` pour les DTOs API et les états composites du lecteur.

## 3. Navigation et Mini-lecteur

- `StatefulShellRoute.indexedStack` gère les 3 onglets (*Sanctuaire*, *Catalogue*, *Thèmes*) avec un `Scaffold` hôte incluant `MiniPlayerBar` + `NavigationBar` personnalisée.
- Le `MiniPlayerBar` écoute `activeEpisodeProvider` et apparaît avec une transition douce (`150ms`) dès qu'un épisode est chargé ou restauré au démarrage.
