# Préparation de release Android

## 1. Configuration requise

- `applicationId` dédié (ex. `app.noema.podcast`).
- `minSdk`: `24` (Android 7.0+), `targetSdk` / `compileSdk`: `35` ou `36` (aligné avec les plateformes installées dans le SDK Android local).
- Permissions `AndroidManifest.xml` :
  - `INTERNET`
  - `WAKE_LOCK`
  - `FOREGROUND_SERVICE`
  - `FOREGROUND_SERVICE_MEDIA_PLAYBACK`
- Activité principale héritant de `AudioServiceActivity` (ou configuration `FlutterActivity` compatible `audio_service`).
- `usesCleartextTraffic="false"` en build `release`.

## 2. Signature et artefacts

- Keystore de signature généré localement et référencé via `key.properties` (strictement exclu de Git).
- Format de distribution Google Play : **Android App Bundle (`.aab`)** via `flutter build appbundle --release --obfuscate --split-debug-info=build/symbols`.
- Format Firebase App Distribution (staging) : **APK** ou **AAB** signé.
