# Objectifs du projet

## 1. Objectifs produit (MVP)

- **O1 — Accès immédiat sans friction** : permettre à tout utilisateur d'écouter un épisode en moins de deux interactions depuis l'ouverture de l'application, sans inscription.
- **O2 — Expérience audio irréprochable** : lecture fluide en streaming avec recherche temporelle instantanée (`Range`), lecture en arrière-plan, contrôles natifs verrouillés, vitesse variable et reprise locale fiable.
- **O3 — Fidélité éditoriale et visuelle** : retranscrire fidèlement l'identité *Sanctuaire Éditorial* des maquettes Stitch dans des widgets Flutter natifs conformes WCAG 2.2 AA.
- **O4 — Chaîne de publication autonome** : permettre à l'éditeur de valider, normaliser et publier un nouvel épisode audio + couverture en une commande CLI sécurisée.

## 2. Objectifs d'ingénierie

- **O5 — Exécution locale complète** : faire tourner backend, CLI de publication et application mobile intégralement en local avant tout déploiement cloud.
- **O6 — Qualité et testabilité** : atteindre une couverture de tests solide sur le domaine, l'API, la pipeline média et les états critiques du lecteur Flutter.
- **O7 — Maîtrise des coûts cloud** : architecture sans serveur à coût quasi nul au repos (Cloud Run à l'échelle zéro, distribution directe depuis Cloud Storage, Firestore).

## 3. Indicateurs de succès du MVP

| Domaine | Critère mesurable |
| :--- | :--- |
| **Démarrage audio** | Temps de mise en lecture < 1,5 s sur connexion 4G/Wi-Fi |
| **Accessibilité** | 0 cible tactile < 48×48dp ; contraste texte >= 4.5:1 |
| **Stabilité** | Taux de sessions sans crash >= 99,5 % (Firebase Crashlytics) |
| **Qualité code** | 0 erreur `flutter analyze`, `ruff`, `pyright` ; 100 % tests verts |
| **Publication** | Publication complète d'un épisode (audio + cover) < 60 s en local |
