# ADR-003 : Stack audio native (`just_audio`, `audio_service`, `audio_session`)

- **Statut** : Acceptée
- **Date** : 2026-12-03

## Contexte
Le MVP exige streaming fluide, contrôle de vitesse, sauts `-15s`/`+30s`, lecture en arrière-plan, contrôles sur écran verrouillé Android/iOS et gestion propre des appels ou déconnexions casque.

## Décision
Utiliser le trio officiel de l'écosystème Ryan Heise vérifié sur pub.dev : **`just_audio`** (moteur de lecture et HTTP `Range`), **`audio_service`** (`BaseAudioHandler` pour MediaSession Android & NowPlaying iOS) et **`audio_session`** (audio focus et interruptions OS).

## Conséquences
- **Positives** : interopérabilité native éprouvée entre les 3 bibliothèques, contrôle complet sur Android/iOS.
- **Négatives** : configuration native obligatoire dans `AndroidManifest.xml` (service foreground `mediaPlayback`) et `Info.plist` (`UIBackgroundModes: audio`).
