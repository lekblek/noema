# Streaming audio et lecture mobile

## 1. Chaîne audio Flutter (`just_audio` + `audio_service` + `audio_session`)

1. **`audio_session`** : configurée avec `AudioSessionConfiguration.music()` (ou `.speech()` — `.music()` permet le contrôle média complet avec pause propre sur interruption téléphonique et gestion `becomingNoisyEventStream` lors du débranchement casque).
2. **`just_audio` (`AudioPlayer`)** : gère le streaming HTTP progressif avec requêtes `Range`, le contrôle de vitesse (`setSpeed`), le positionnement (`seek`), le buffer et la remontée des erreurs réseau/décodage.
3. **`audio_service` (`NoemaAudioHandler extends BaseAudioHandler`)** :
   - Encapsule l'`AudioPlayer` unique de l'application.
   - Publie `MediaItem` (id, title, artist, duration, artUri) vers Android `MediaSession` et iOS `MPNowPlayingInfoCenter`.
   - Expose les actions système : `play`, `pause`, `seek`, `rewind` (`-15s`), `fastForward` (`+30s`), `stop`.
   - Configuré côté Android (`AndroidManifest.xml` + `AudioServiceActivity` + service foreground `mediaPlayback`) et iOS (`UIBackgroundModes: audio` dans `Info.plist`).

## 2. Formats audio et contraintes streaming

- **Format recommandé** : **AAC-LC dans conteneur MP4/M4A (`.m4a`, `audio/mp4`)** avec flag **`-movflags +faststart`** (atome `moov` placé en tête de fichier pour démarrage instantané sans téléchargement complet) ou **MP3 CBR 128 kbps** en compatibilité universelle.
- **Support HTTP `Range` obligatoire** :
  - En production, Google Cloud Storage répond nativement aux en-têtes `Range: bytes=...` par `206 Partial Content` et `Accept-Ranges: bytes`.
  - En local, le routeur `/media/{path}` de FastAPI utilise `FileResponse` / réponse partielle vérifiée par test automatisé (`Range: bytes=0-1023` → `206`).

## 3. Machine à états du lecteur

```mermaid
stateDiagram-v2
    [*] --> Idle
    Idle --> Loading : loadEpisode(startPos)
    Loading --> Buffering : network buffering
    Loading --> Playing : ready + play
    Loading --> Unavailable : stream/http error
    Buffering --> Playing : buffer sufficient
    Buffering --> Unavailable : timeout / 4xx / 5xx
    Playing --> Paused : pause / interruption / noisy
    Paused --> Playing : play / resume
    Playing --> Completed : position >= duration
    Completed --> Playing : replay()
    Unavailable --> Loading : retry()
```
