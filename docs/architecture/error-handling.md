# Gestion centralisée des erreurs

## 1. Backend FastAPI

Toutes les exceptions métier héritent de `NoemaError` (`code`, `status_code`, `message`, `details`) et sont interceptées par des gestionnaires globaux dans `app/core/errors.py`.

Format de réponse uniforme :
```json
{
  "error": {
    "code": "EPISODE_NOT_FOUND",
    "message": "L'épisode demandé est introuvable.",
    "request_id": "req_01J..."
  }
}
```
- **Erreurs de validation (`422`)** : reformulées dans la même enveloppe sans exposer les internals Python.
- **Erreurs inattendues (`500`)** : journalisées avec traceback côté serveur (`request_id` corrélé) et renvoyant un message générique au client.

## 2. Mobile Flutter

Modélisation via classe scellée `AppFailure` (Freezed) :
- `NetworkUnavailable` → déclenche SCR-12 (*Connexion interrompue*) ou bascule cache hors-ligne.
- `ServerFailure` / `TimeoutFailure` → message calme avec action *Réessayer*.
- `NotFoundFailure` → état vide dédié.
- `AudioPlaybackFailure` → affiche `#state-banner` (*Audio momentanément indisponible*) dans le lecteur avec bouton *Réessayer*, sans faire planter l'application.

Les erreurs techniques inattendues sont capturées via `FlutterError.onError` et `PlatformDispatcher.instance.onError` (remontées à Firebase Crashlytics en staging/prod uniquement).
