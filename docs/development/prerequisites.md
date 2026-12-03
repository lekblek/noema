# Prérequis techniques

## État observé sur le poste Windows actuel (Phase 00)

| Outil | Statut observé | Version / Emplacement | Rôle |
| :--- | :--- | :--- | :--- |
| **Git** | Installé | `2.56.1.windows.1` | Contrôle de version |
| **Flutter SDK** | Installé | `3.50.1` (stable) — `C:\Tools\flutter` | Application mobile |
| **Dart SDK** | Installé | `3.14.0` (inclus dans Flutter) | Langage mobile |
| **Python** | Installé | `3.14.10` | Backend & CLI publication |
| **uv** | Installé | `0.12.19` | Gestionnaire paquets & venv Python |
| **FFmpeg / FFprobe** | Installé | `8.1` (`gyan.dev`) | Inspection & normalisation audio |
| **Docker** | Installé | `29.10.1` *(démon à vérifier hors sandbox)* | Conteneurisation backend |
| **Java (JDK)** | Installé | OpenJDK Temurin `25.0.4.1` | Build Android Gradle |
| **Android SDK** | Installé | `%LOCALAPPDATA%\Android\Sdk` (API 33–36.1, build-tools 35–37, `adb.exe`, emulator, NDK) | Compilation & tests Android |
| **Ruff / Pyright / Pytest** | Non globaux | Gérés par projet via `uv add --dev` | Qualité & tests Python |
| **gcloud CLI** | Absent | À installer uniquement avant Phase 07 (Cloud) | Déploiement GCP |
| **Firebase CLI** | Absent | À installer uniquement avant Phase 07 (Firebase) | App Distribution / Crashlytics |
| **Xcode / macOS** | Non disponible sur Windows | Requis en CI macOS ou poste Mac | Builds iOS `.ipa` |
