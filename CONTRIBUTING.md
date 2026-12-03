# CONTRIBUTING.md — Guide de contribution

Merci de contribuer à **Noema**. Ce projet suit un développement structuré phase par phase.

## 1. Principes généraux

- Respecter strictement le périmètre MVP défini dans [docs/product/mvp-scope.md](docs/product/mvp-scope.md).
- Tout code produit doit être typé, formaté, linté et couvert par des tests automatisés.
- Toute décision structurante doit faire l'objet d'un ADR dans [docs/decisions/](docs/decisions/README.md).

## 2. Prérequis et environnement

Consulter [docs/development/prerequisites.md](docs/development/prerequisites.md) et [docs/development/windows-setup.md](docs/development/windows-setup.md).

## 3. Standards de code

- **Flutter / Dart** : `dart format`, `flutter analyze`, tests via `flutter test`. Voir [docs/development/coding-standards.md](docs/development/coding-standards.md).
- **Python** : `uv run ruff check .`, `uv run ruff format --check .`, `uv run pyright`, `uv run pytest`.

## 4. Workflow Git et commits

- Branches : `main` (stable), `feat/<phase-ou-sujet>`, `fix/<sujet>`, `docs/<sujet>`.
- Commits conventionnels : `feat(mobile): ...`, `fix(backend): ...`, `docs(roadmap): ...`, `chore(infra): ...`.
- Les opérations Git modifiant l'historique (`commit`, `push`, `rebase`, `tag`) sont exécutées par le mainteneur humain.
- Détails complets dans [docs/development/git-workflow.md](docs/development/git-workflow.md).

## 5. Revue et validation

Relier le changement à l’exigence et à sa preuve. Vérifier les entrées
invalides, les erreurs partielles et la compatibilité des appelants. Pour une
évolution HTTP, régénérer OpenAPI et examiner les différences de statuts,
d’en-têtes et de schémas. Pour un changement média ou stockage, utiliser des
fixtures temporaires et vérifier la préservation des données existantes.

Inclure dans la revue les résultats des commandes et les limites des tests.
Les incidents reproductibles et les risques hérités restent tracés vers le
prochain jalon.

Voir [docs/development/quality-gates.md](docs/development/quality-gates.md) et [docs/roadmap/definition-of-done.md](docs/roadmap/definition-of-done.md).
