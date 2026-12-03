# Stratégie de test

## 1. Pyramide de tests

1. **Tests unitaires** :
   - **Python (`pytest`)** : services de catalogue, recherche, validation schémas Pydantic, parseurs `ffprobe`, contrôleurs de sécurité (path traversal, magic bytes).
   - **Flutter (`flutter_test`)** : jetons, thèmes, contraste, typographie et mouvement en phase 03. Étendre aux notifiers Riverpod, erreurs, dépôts Drift et lecteur lors de leur intégration.
2. **Tests de widgets et Golden Tests (`flutter_test`)** :
   - Rendu des treize composants dans les deux thèmes, libellés longs, cibles et sémantique, états de chargement/vide/erreur, zoom 1×, 1,5× et 2×. Étendre les tests aux écrans clés à partir de la phase 04.
3. **Tests d'intégration** :
   - **Backend (`pytest` + `TestClient` / `httpx2`)** : routes `/v1/*`, `/health/*` et `/media/*`. Les tests du contrat ASGI sont complétés par une recette quand Uvicorn écoute réellement sur la boucle locale.
   - **Publisher CLI** : fichiers temporaires, audio synthétique et image Pillow. FFmpeg et FFprobe traitent les fixtures. Les tests contrôlent le verrou, le retour arrière et la visibilité du catalogue au point d’engagement.
   - **Mobile (`integration_test`)** : galerie sur Android en phase 03. Le parcours critique Sanctuaire → Catalogue → Détails → Lecture/Pause → Reprise après redémarrage → Paramètres sera couvert une fois ces fonctionnalités livrées. Voir les [preuves et commandes](../audits/phase-03/validation-evidence.md).

## 2. Règle d'or

Aucun test ignoré (`skip`), aucun mock contournant la logique métier testée ; toute correction de bug commence par un test reproduisant le bug.
