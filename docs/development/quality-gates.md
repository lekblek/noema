# Portes de qualité (Quality Gates)

Aucune phase ou tâche ne peut être validée sans passage complet des portes applicables :

## 1. Backend & Publisher CLI (`backend/`, `tools/publisher/`)
- `uv run ruff check .` → 0 erreur
- `uv run ruff format --check .` → 0 écart
- `uv run pyright` → 0 erreur de type
- `uv run pytest` → 100 % des tests passés

## 2. Application mobile (`mobile/`)
- `dart format --output=none --set-exit-if-changed .` → 0 écart
- `flutter analyze` → 0 erreur, 0 warning
- `flutter test` → 100 % des tests unitaires, widget et golden verts
- Vérification accessibilité : 0 cible tactile < `48×48dp`, contraste thème clair/sombre validé, support `textScaler = 2.0`.

## 3. Sécurité & Documentation
- Aucun secret ou fichier `.env` suivi par Git.
- Contrats OpenAPI synchronisés avec les modèles Dart.
- `docs/roadmap/steps.md` et `docs/roadmap/progress.md` mis à jour après vérification effective.
