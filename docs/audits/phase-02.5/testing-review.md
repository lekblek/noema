# Revue des tests

Les suites de référence comptaient 93 cas backend et 58 cas publisher.
Les suites consolidées comptent 107 cas backend et 70 cas publisher.
Les tests existants ont été conservés. Le test de résolution via PATH
fixe désormais explicitement un nom d’exécutable pour rester déterministe
lorsqu’une version absolue corrigée est fournie dans l’environnement.

## Couverture comportementale renforcée

- HTTP et domaine. Revalidation média GET/HEAD, Range ignoré sur HEAD,
  unité Range inconnue, limite après montage ASGI et date hors bornes UTC.
- Persistance. Remplacement de même taille et date, corruption après
  lecture en cache, suppression, copie incomplète et absence d’écrasement.
- Publisher. Validation sur copies privées, croissance bornée,
  métadonnées lues sur le fichier vérifié, après remplacement visible,
  silence et diagnostics CLI.
- Recettes indépendantes. Uvicorn en processus réel, Swagger dans une roue
  hors checkout, deux processus CLI pour les conflits et copie de restauration.

Les erreurs de disque injectées servent à vérifier la transaction.
Les tests de codec et de débit utilisent FFmpeg et FFprobe réels.
Les jeux synthétiques sont nécessaires à la reproductibilité. Les
exceptions Windows et Unix sont exercées avec des chemins et des
environnements temporaires, sans catalogue éditorial réel.

## Cible de couverture

Viser au moins 85 % en couverture combinée lignes et branches pour chaque
package permet de détecter les régressions globales sans biaiser les tests.
Faire primer des régressions nommées pour chaque famille critique, dont
écritures partielles, rejet de chemin et annulation du streaming.
La couverture ne remplace ni les tests de contrat ni la recette externe.
Les scripts d’entrée et certains cas de permissions peuvent exiger un
processus indépendant. Les chiffres observés et leur méthode sont
dans les [preuves](validation-evidence.md).
