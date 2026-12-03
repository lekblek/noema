# Scalabilité et performance

## 1. Profil de charge du MVP

Noema est un système **fortement orienté lecture** (*read-heavy*) avec un catalogue éditorial à croissance maîtrisée (dizaines à quelques centaines d'épisodes) et un trafic potentiel en pics lors de la sortie d'un épisode.

## 2. Comportement local et leviers cibles

Le dépôt local lit et valide un instantané JSON. L’ETag permet une réponse sans corps quand la représentation est inchangée, après calcul de la réponse. Les fichiers média sont lus par blocs après vérification de leur présence et de leur publication. [Mesures de phase 02.5](../audits/phase-02.5/performance-review.md).

Les choix cloud ci-dessous décrivent la cible.

1. **Déchargement complet du trafic média sur Cloud Storage** :
   - Les flux audio (20–50 Mo/épisode) et les couvertures ne passent **jamais** par Cloud Run en production.
   - GCS (et optionnellement Cloud CDN) absorbe nativement la bande passante et les requêtes `Range`.
2. **Cache HTTP et cache mobile** :
   - Les métadonnées `/v1/*` retournent `Cache-Control` + `ETag` pour réduire les requêtes redondantes.
   - L'application Flutter cache le catalogue localement (Drift) et les images (`cached_network_image`).
3. **Cloud Run auto-scalable** :
   - Mise à l'échelle automatique `0 → N` instances selon la concurrence (`concurrency=80`).
   - Évaluer un cache mémoire à expiration courte si les mesures Firestore montrent un besoin.
