# Workflow Git

## 1. Modèle de branches

- `main` : branche principale toujours propre, compilable et testée.
- `feat/<phase-ou-sujet>` : développement d'une phase ou fonctionnalité (ex. `feat/phase-01-backend-api`).
- `fix/<sujet>` : correction de bug ciblée.
- `docs/<sujet>` : mises à jour documentaires.

## 2. Format des commits (Conventional Commits)

```text
<type>(<scope>): <résumé impératif court en anglais ou français cohérent>
```
- **Types** : `feat`, `fix`, `docs`, `refactor`, `test`, `chore`, `ci`, `perf`.
- **Scopes** : `init`, `mobile`, `backend`, `publisher`, `design`, `infra`, `docs`, `roadmap`.
- Exemples :
  - `docs(init): initialize noema monorepo documentation and architecture`
  - `feat(backend): add v1 catalog endpoints and range media router`
  - `feat(mobile): implement audio service background handler`

## 3. Gouvernance des opérations Git

- Les opérations modifiant l'historique (`git commit`, `git push`, `git tag`, `git rebase`, `git reset`) restent sous le contrôle explicite de l'utilisateur humain.
- L'agent prépare les changements, vérifie `git status` / `git diff` et propose les commandes exactes à exécuter en fin de phase.
