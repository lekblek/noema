# Definition of Done (DoD)

Une tâche de `steps.md` n'est considérée comme **terminée (`[x]`)** que si l'ensemble des conditions suivantes est vérifié :

1. **Conformité fonctionnelle** : tous les critères d'acceptation de la tâche sont satisfaits sans contournement ni stub factice.
2. **Qualité & Typage** :
   - Python : `ruff check`, `ruff format --check`, `pyright` sans erreur.
   - Dart/Flutter : `dart format`, `flutter analyze` sans warning ni erreur.
3. **Tests automatisés** : tests unitaires, d'intégration ou widget/golden correspondants écrits, exécutés après la dernière modification et 100 % verts.
4. **Conformité Stitch & WCAG 2.2 AA** *(pour toute tâche UI)* : rendu vérifié en thèmes sombre et clair, cibles >= `48×48dp`, contraste >= `4.5:1`, support `textScaler`.
5. **Sécurité & Confidentialité** : aucun secret en clair, aucune donnée utilisateur ni tracking ajouté.
6. **Traçabilité** : documentation impactée mise à jour, case cochée dans `steps.md` avec preuve de vérification rapportée. Une évolution du contrat doit mettre à jour le schéma versionné et ses tests. Les écarts différés ont un responsable, un jalon et des conditions de clôture.
