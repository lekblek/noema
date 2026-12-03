# Standards de code

## 1. Dart & Flutter (`mobile/`)

- **Analyse statique** : `flutter_lints` strict activé dans `analysis_options.yaml` ; zéro warning toléré.
- **Formatage** : `dart format` obligatoire (largeur par défaut 80 caractères).
- **Conventions** :
  - Noms de fichiers en `snake_case.dart`, classes en `PascalCase`, variables/méthodes en `camelCase`.
  - Préférer des widgets petits, `const` dès que possible, et extraire des sous-widgets nommés plutôt que des méthodes `_buildXxx()` géantes.
  - Aucune couleur ni taille de police codée en dur dans les écrans : tout passe par `Theme.of(context)` / `NoemaSpacing` / `NoemaRadii`.
  - Commenter le *pourquoi* non évident, jamais le *quoi*.

## 2. Python (`backend/`, `tools/publisher/`)

- **Style & Lint** : **Ruff** (`E`, `F`, `I`, `UP`, `B`, `SIM`, `S` règles de sécurité Bandit intégrées) + `ruff format`.
- **Typage** : **Pyright** en mode `strict` dans les deux projets — annotations de type complètes sur toutes les fonctions publiques et schémas Pydantic v2.
- **Conventions** :
  - Fonctions courtes à retour anticipé (*early return*).
  - Pas d'effets de bord au niveau module à l'import (factory `create_app()`).
  - Jamais `shell=True` dans `subprocess`.
