# Configuration de l'environnement Windows

## 1. Variables d'environnement recommandées

Dans les vérifications initiales, `ANDROID_HOME` et `FLUTTER_ROOT` n'étaient pas exposés dans l'environnement utilisateur par défaut bien que les SDK soient présents. Configurer si nécessaire :

- `ANDROID_HOME` = `C:\Users\<utilisateur>\AppData\Local\Android\Sdk`
- Ajouter au `PATH` :
  - `C:\Tools\flutter\bin`
  - `%LOCALAPPDATA%\Android\Sdk\platform-tools`
  - `%LOCALAPPDATA%\Android\Sdk\cmdline-tools\latest\bin`
  - `%USERPROFILE%\.local\bin` (pour `uv`)

## 2. Vérifications PowerShell

```powershell
# Vérifier Flutter & Android (en terminal interactif avec accès réseau si premier run)
flutter doctor -v

# Vérifier Python & uv
python --version
uv --version

# Vérifier FFmpeg / FFprobe
ffmpeg -version
ffprobe -version
```

## 3. Démarrage du backend

Suivre les [commandes PowerShell du guide backend](../../backend/README.md#démarrer-sur-windows) puis le [guide de connexion Android](local-environment.md#accès-depuis-android).

## 4. Notes spécifiques Windows

- **PowerShell 5.1** : utiliser `;` au lieu de `&&` pour chaîner des commandes en script PowerShell.
- **Émulateur Android → Backend local** : depuis l'émulateur Android, `localhost` désigne l'émulateur lui-même. Utiliser `http://10.0.2.2:8000/v1` dans `--dart-define=NOEMA_API_BASE_URL=...` ; sur appareil physique via USB, exécuter `adb reverse tcp:8000 tcp:8000` et cibler `http://127.0.0.1:8000/v1`.
- **Docker Desktop** : vérifier que Docker Desktop est démarré et que les droits d'accès à `%USERPROFILE%\.docker\config.json` sont valides avant d'exécuter `docker build`.
- **iOS sur Windows** : les builds iOS nécessitent macOS/Xcode (exécutés via runner `macos-latest` sur GitHub Actions ou un Mac dédié).
