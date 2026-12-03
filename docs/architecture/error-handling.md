# Gestion centralisée des erreurs

## 1. Backend FastAPI

Toutes les exceptions métier héritent de `NoemaError` (`code`, `status_code`, `message`) et sont interceptées par des gestionnaires globaux dans `app/core/errors.py`.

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
- **Erreurs inattendues (`500`)** : journalisées côté serveur avec identifiant de corrélation et positions dans la pile, sans message d’exception ni extrait source. Le client reçoit un message générique.
- **Médias et catalogue** : un média indisponible ou privé renvoie `404`, une plage mal formée `400`, une plage hors fichier `416` et un catalogue invalide `503`.
- **Corrélation** : `X-Request-ID` renvoyé dans l’en-tête et dans l’enveloppe d’erreur. Un identifiant entrant est accepté s’il compte de 1 à 64 caractères ASCII alphanumériques, tirets et tirets bas, avec une initiale alphanumérique. Sinon le serveur en génère un.

## 2. Mobile Flutter

Modélisation via classe scellée `AppFailure` (Freezed) :
- `NetworkUnavailable` → déclenche SCR-12 (*Connexion interrompue*) ou bascule cache hors-ligne.
- `ServerFailure` / `TimeoutFailure` → message calme avec action *Réessayer*.
- `NotFoundFailure` → état vide dédié.
- `AudioPlaybackFailure` → affiche `#state-banner` (*Audio momentanément indisponible*) dans le lecteur avec bouton *Réessayer*, sans faire planter l'application.

Les erreurs techniques inattendues sont capturées via `FlutterError.onError` et `PlatformDispatcher.instance.onError` (remontées à Firebase Crashlytics en staging/prod uniquement).
