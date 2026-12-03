# Plan d’audit et de consolidation

## Périmètre

Phases 00, 01 et 02 au commit `5511409`. La revue couvre la vision et les règles
du MVP, les dix ADR, les références Stitch, le contrat FastAPI, le catalogue
JSON, les médias et la publication privée. Les recettes utilisent des données
synthétiques en répertoires isolés et des serveurs sur boucle locale.

## Déroulement

1. Inventorier les fichiers suivis et les artefacts de travail. Rejouer la base
   de tests et identifier le périmètre effectivement livré.
2. Examiner en parallèle le backend, le publisher et le corpus documentaire.
   Contre-vérifier les remontées par lecture du code ou par un test ciblé.
3. Prioriser dans le registre, corriger les défauts du périmètre et rattacher
   chaque correction à une preuve. Documenter la dette restante et son jalon.
4. Mesurer en local 100, 1 000 et 10 000 épisodes. Comparer la latence P95
   avec NFR-04 et distinguer les mesures des hypothèses cloud.
5. Rejouer les vérifications de lint, types, tests, couverture, sécurité,
   contrat et recette éditoriale après les corrections.
6. Relier les exigences, les décisions et les preuves. Réviser le statut
   de la feuille de route et transmettre les prérequis à la phase 03.

## Priorité et fermeture

P0 critique, P1 important, P2 amélioration significative, P3 optimisation ou
dette acceptable. Les tâches se ferment avec une observation ou une commande
vérifiable. Les limites d’environnement et les essais repoussés figurent dans
les preuves et le registre. Le verdict final distingue la préparation de
Flutter de la préparation à une exposition publique de l’API.
