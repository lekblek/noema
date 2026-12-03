# Préparation de release iOS

## 1. Configuration requise

- Bundle Identifier dédié (ex. `app.noema.podcast`), plateforme minimale `iOS 15.0`.
- `Info.plist` :
  - `UIBackgroundModes` contenant `audio`.
  - Configuration ATS stricte (HTTPS uniquement en production).
  - Aucune permission micro/caméra inutile (`Podfile` configuré pour exclure les permissions non utilisées si nécessaire pour l'App Store Review).

## 2. Build et distribution

- Exécution requise sur **macOS + Xcode** (poste Mac ou runner CI `macos-latest`).
- **Staging** : distribution ad-hoc / TestFlight ou Firebase App Distribution.
- **Production** : archive Xcode / `flutter build ipa --release --obfuscate --split-debug-info=build/symbols`, upload vers App Store Connect et envoi des `dSYM` à Crashlytics.
