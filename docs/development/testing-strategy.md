# Stratégie de test

## 1. Pyramide de tests

1. **Tests unitaires** :
   - **Python (`pytest`)** : services de catalogue, recherche, validation schémas Pydantic, parseurs `ffprobe`, contrôleurs de sécurité (path traversal, magic bytes).
   - **Flutter (`flutter_test`)** : notifiers Riverpod, mapping erreurs `AppFailure`, dépôts Drift (en mémoire), formatage des durées et logique d'état du lecteur.
2. **Tests de widgets et Golden Tests (`flutter_test`)** :
   - Rendu des écrans clés en thèmes sombre et clair, états de chargement/vide/erreur, vérification des `Semantics`, absence d'overflow sous `textScaler = 2.0`.
3. **Tests d'intégration** :
   - **Backend (`pytest` + `TestClient` / `httpx2`)** : routes `/v1/*`, `/health/*` et `/media/*`. Les tests du contrat ASGI sont complétés par une recette quand Uvicorn écoute réellement sur la boucle locale.
   - **Publisher CLI** : fichiers temporaires, audio synthétique et image Pillow. FFmpeg et FFprobe traitent les fixtures. Les tests contrôlent le verrou, le retour arrière et la visibilité du catalogue au point d’engagement.
   - **Mobile (`integration_test`)** : parcours critique Sanctuaire → Catalogue → Détails → Lecture/Pause → Reprise après redémarrage → Paramètres.

## 2. Règle d'or

Aucun test ignoré (`skip`), aucun mock contournant la logique métier testée ; toute correction de bug commence par un test reproduisant le bug.
