# Plan de remédiation

1. Traiter les problèmes P1 de fonctionnement et d’intégrité dans les
   chemins normalisés. Tester l’installation hors checkout, la validation
   éditoriale, la visibilité et la reprise sur données jetables.
2. Corriger les écarts HTTP et documentaires qui peuvent conduire à un
   mauvais client. Maintenir le schéma versionné et tester les en-têtes
   réellement reçus.
3. Réduire le coût mesuré des lectures JSON avec un instantané par version.
   Tester le remplacement à taille et date de modification égales, la
   suppression et le fichier corrompu.
4. Actualiser les guides locaux, le C4, la feuille de route, la matrice de
   traçabilité et la passation. Les preuves de chaque décision sont dans
   le [registre des constats](findings.md).
5. Rejouer l’audit statique, les tests sur Python supportés, la roue backend,
   le benchmark et la recette Uvicorn. Classer la dette restante dans le
   [registre des risques](risk-register.md).
