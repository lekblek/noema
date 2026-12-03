# Dépannage (Troubleshooting)

## 1. Flutter sous Windows / Sandbox

- **`flutter` ou `dart` se bloque en mode sans réseau** : préparer les caches avec `flutter precache` et, après la création du client, `flutter pub get` lorsque le réseau est disponible. Les vérifications mobiles sont prévues à partir de la phase 03.
- **`ANDROID_HOME` non reconnu** : pointer vers `%LOCALAPPDATA%\Android\Sdk` et accepter les licences via `flutter doctor --android-licenses`.
- **Connexion émulateur Android → API locale** : `127.0.0.1` depuis Android cible le téléphone virtuel, pas l'hôte Windows ; utiliser `http://10.0.2.2:8000/v1` ou `adb reverse tcp:8000 tcp:8000`.

## 2. Audio (`just_audio` / `audio_service`, phases mobiles)

- **Impossible de déplacer le curseur (seek) en local** : vérifier que l'endpoint `/media/...` renvoie bien `Accept-Ranges: bytes` et `206 Partial Content`, et que le `.m4a` a été encodé avec `-movflags +faststart`.
- **Lecture coupée à l'extinction de l'écran Android** : vérifier dans `AndroidManifest.xml` la permission `FOREGROUND_SERVICE` / `FOREGROUND_SERVICE_MEDIA_PLAYBACK` et l'utilisation de `AudioServiceActivity`.

## 3. Python / `uv` / FFmpeg

- **`ffprobe` introuvable** : vérifier `ffmpeg -version` et `ffprobe -version` dans le `PATH`, ou renseigner `FFMPEG_BIN` / `FFPROBE_BIN` dans `.env`.
- **Docker config access denied** : vérifier que Docker Desktop est lancé et accessible par l'utilisateur Windows courant.

## 4. Catalogue local et publication

| Symptôme | Contrôle |
| --- | --- |
| Le client reçoit un catalogue vide | Vérifier les chemins du serveur et du publisher. Un fichier catalogue absent représente un catalogue vide. Le [jeu de démonstration](../../data/seed/README.md) imprime les chemins à reprendre. |
| `503` sur `/health/ready` | Contrôler les permissions et la validité du JSON. Vérifier une copie séparée avant restauration. |
| La fiche répond mais le média renvoie `404` | Vérifier le fichier, l’accès au chemin et la racine média, puis vérifier la paire catalogue/médias. |
| Le CLI a été interrompu | Suivre le [runbook de reprise](../deployment/backup-and-recovery.md#incident-pendant-la-publication). |
