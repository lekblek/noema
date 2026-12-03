# Sauvegarde et reprise (Backup & Recovery)

## 1. Sources de vérité

- **Code & Configuration** : dépôt Git hébergé (code, schémas, scripts infra, manifestes d'épisodes).
- **Médias sources** : conservés côté éditeur ; le bucket GCS utilise le **Object Versioning** (avec règle cycle de vie supprimant les versions non courantes après 30 jours) pour prévenir toute suppression accidentelle.
- **Catalogue Firestore** : export planifié ou snapshot JSON généré avant chaque publication importante via `tools/publisher` (`export-catalog`).

## 2. Procédure de reprise

1. En cas d'erreur de publication d'un épisode : conserver les versions précédentes GCS et restaurer le document Firestore ou repasser la commande `noema-publish` depuis le dossier source validé.
2. En cas de régression API : retour arrière immédiat (*rollback*) vers la révision Cloud Run précédente en une commande.
