# ADR-004 : Persistance locale mobile via Drift (SQLite) et `shared_preferences`

- **Statut** : Acceptée
- **Date** : 2026-12-03

## Contexte
Noema doit persister localement la progression d'écoute par épisode, le dernier épisode actif, le cache catalogue pour le mode hors-ligne (prévu sur l'écran Erreur réseau Stitch) et les préférences utilisateur (thème, vitesse par défaut, lecture continue).

## Décision
- **`shared_preferences`** pour les réglages simples clé/valeur (`theme_mode`, `default_speed`, `continuous_play`, `last_episode_id`).
- **`drift`** (SQLite typé en Dart) pour les tables structurées `playback_progress` et `cached_episodes`.

## Alternatives écartées
- Tout stocker dans `shared_preferences` : inadapté au cache de dizaines d'épisodes structurés et aux écritures fréquentes toutes les 5 s.
- Hive : moins robuste sur les requêtes structurées et la maintenance long terme que SQLite/Drift.

## Conséquences
- Requêtes sûres à la compilation, migrations maîtrisées et tests en mémoire faciles via `NativeDatabase.memory()`.
