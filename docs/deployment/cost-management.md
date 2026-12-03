# Maîtrise des coûts cloud

## 1. Principes d'économie

- **Scale-to-zero Cloud Run** : `min-instances=0` afin de ne payer aucune instance inactive.
- **Distribution directe depuis GCS** : les fichiers audio ne transitent jamais par Cloud Run (évite le double coût compute + egress).
- **Cache client & HTTP** : `Cache-Control: public, max-age=31536000, immutable` sur médias + cache HTTP sur `/v1/*` + cache SQLite mobile réduisent drastiquement les lectures Firestore et le trafic GCS répété.
- **Rétention Artifact Registry & Logs** : politique de nettoyage automatique des anciennes images Docker (garder les 5 dernières versions) et rétention logs 30 jours.

## 2. Garde-fous budgétaires

- Configurer des alertes de budget GCP (ex. seuils 50 %, 80 %, 100 % du budget mensuel défini lors de l'activation cloud).
- Conserver `max-instances` borné sur Cloud Run (ex. `max-instances=5` au lancement) pour éviter toute dérive en cas de pic anormal ou d'abus.
