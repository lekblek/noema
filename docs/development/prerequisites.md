# Prérequis techniques

## État observé sur le poste Windows (phases 00 et 01)

| Outil | Statut observé | Version / Emplacement | Rôle |
| :--- | :--- | :--- | :--- |
| **Git** | Installé | `2.56.1.windows.1` | Contrôle de version |
| **Flutter SDK** | Installé | `3.50.1` (stable) — `C:\Tools\flutter` | Application mobile |
| **Dart SDK** | Installé | `3.14.0` (inclus dans Flutter) | Langage mobile |
| **Python** | Installé | `3.14.10` | Backend & CLI publication |
| **uv** | Installé | `0.12.19` | Gestionnaire paquets & venv Python |
| **FFmpeg / FFprobe** | Installé | `8.1` (`gyan.dev`) | Inspection & normalisation audio |
| **Docker** | Installé | `29.10.1` (client et démon observés) | Conteneurisation backend |
| **Java (JDK)** | Installé | OpenJDK Temurin `25.0.4.1` | Build Android Gradle |
| **Android SDK** | Installé | `%LOCALAPPDATA%\Android\Sdk` (API 33–36.1, build-tools 35–37, `adb.exe`, emulator, NDK) | Compilation & tests Android |
| **Ruff / Pyright / Pytest** | Non globaux | Backend verrouillé avec Ruff `0.17.6`, Pyright `1.1.414`, Pytest `9.2.0` | Qualité & tests Python |
| **Node.js** | Installé | Disponible pour exécuter Pyright | Analyse de types |
| **gcloud CLI** | Absent | À installer uniquement avant Phase 07 (Cloud) | Déploiement GCP |
| **Firebase CLI** | Absent | À installer uniquement avant Phase 07 (Firebase) | App Distribution / Crashlytics |
| **Xcode / macOS** | Non disponible sur Windows | Requis en CI macOS ou poste Mac | Builds iOS `.ipa` |

## FFmpeg pour les médias réels

Utiliser une distribution tenue à jour qui intègre les correctifs de sécurité du fournisseur. La phase 02.5 a validé sous Windows le build portable BtbN de FFmpeg et FFprobe `n8.1.4`, après contrôle SHA-256 de l’archive. Les mesures avec le FFmpeg `8.1` du PATH et le paquet Ubuntu `6.1.1` de WSL constituent des bases de comparaison sur fixtures.

Configurer `FFMPEG_BIN` et `FFPROBE_BIN` avec les chemins absolus de l’installation corrigée choisie. Conserver les chemins propres au poste dans l’environnement local et vérifier chacun des exécutables avec `-version`. Sous Linux, prendre en compte les correctifs rétroportés documentés pour le paquet installé. [Téléchargements référencés par FFmpeg](https://ffmpeg.org/download.html#get-packages--executable-files) · [Version FFmpeg 8.1](https://ffmpeg.org/download.html#release_8.1) · [Avis de sécurité FFmpeg](https://www.ffmpeg.org/security.html) · [Correctifs du distributeur Ubuntu](https://ubuntu.com/security/notices/USN-8915-1).
