# Portes de qualité (Quality Gates)

Aucune phase ou tâche ne peut être validée sans passage complet des portes applicables :

## 1. Backend et publisher CLI (`backend/`, `tools/publisher/`)

- `uv sync --locked` et `uv lock --check` dans chaque projet.
- `uv run ruff check .` → 0 erreur
- `uv run ruff format --check .` → 0 écart
- `uv run pyright` → 0 erreur de type
- `uv run pytest` → 100 % des tests passés

## 2. Application mobile (`mobile/`)
- `flutter pub get` et contrôle des dépendances verrouillées avec `flutter pub outdated` et le service d’avis de sécurité.
- `dart format --output=none --set-exit-if-changed .` → 0 écart
- `flutter analyze` → 0 erreur, 0 warning
- `flutter test` → 100 % des tests unitaires, widget et golden verts
- `flutter test --coverage`, `flutter build apk --debug` et recette d’intégration sur Android. Consigner la portée de la couverture et les limites natives.
- Vérification accessibilité : 0 cible tactile < `48×48dp`, contraste thème clair/sombre validé, support `textScaler = 2.0`.

## 3. Sécurité & Documentation
- Aucun secret ou fichier `.env` suivi par Git.
- Contrat OpenAPI régénéré à l’identique par les tests backend. Synchronisation avec les DTO Dart à partir de leur introduction en phase 04.
- `docs/roadmap/steps.md` et `docs/roadmap/progress.md` mis à jour après vérification effective.
