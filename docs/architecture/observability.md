# Observabilité

## 1. Backend (Cloud Logging & Cloud Monitoring)

- **Journalisation structurée** : JSON structuré sur `stdout` en staging/production (champs : `timestamp`, `severity`, `request_id`, `method`, `path`, `status_code`, `duration_ms`).
- **Corrélation** : middleware générant/propageant un `X-Request-ID` sur chaque réponse HTTP et dans chaque log d'erreur.
- **Métriques & alertes** :
  - Taux d'erreurs HTTP `5xx` (> 1 % sur 5 min).
  - Latence P95 des endpoints `/v1/*` (> 500 ms).
  - Sondes `/health/live` et `/health/ready` supervisées par Cloud Run.

## 2. Mobile (Firebase Crashlytics)

- **Zéro tracking comportemental** : aucun analytics marketing ou profilage d'écoute (conformément aux engagements du Sanctuaire).
- **Crashlytics uniquement pour la stabilité technique** : capture des crashs natifs et exceptions Dart non gérées en build staging/release, avec contexte technique minimal (version app, OS, état réseau/lecteur anonymisé, sans aucune donnée personnelle).
