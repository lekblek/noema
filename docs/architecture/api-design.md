# Conception de l'API REST (`/v1/`)

## 1. Conventions générales

- **Préfixe de version** : `/v1`
- **Format** : `application/json; charset=utf-8`
- **Cache HTTP** : `ETag` calculé à partir de la représentation JSON et `Cache-Control: public, max-age=60` sur les lectures du catalogue. Avec un `If-None-Match` correspondant, le serveur renvoie `304` sans corps.
- **Erreurs** : [enveloppe JSON et identifiant de corrélation](error-handling.md). Les erreurs et les sondes utilisent `Cache-Control: no-store`.
- **Contrat** : [OpenAPI versionné](../../backend/openapi.json), servi sous `/openapi.json` et consultable dans Swagger hors ligne sous `/docs` en développement.

## 2. Endpoints du MVP

| Méthode | Chemin | Description | Paramètres / Réponse |
| :--- | :--- | :--- | :--- |
| `GET` | `/health/live` | Sonde de vie | `200 {"status":"ok"}` |
| `GET` | `/health/ready` | Sonde de disponibilité (vérifie accès catalogue) | `200 {"status":"ready"}` ou `503` |
| `GET` | `/v1/sanctuary` | Agrégat de l'accueil (featured + quote + récents) | `SanctuaryResponse` |
| `GET` | `/v1/episodes` | Liste paginée des épisodes publiés | `?theme=<slug>&limit=20&offset=0` → `EpisodeListResponse` |
| `GET` | `/v1/episodes/{slug}` | Détails complets d'un épisode | `EpisodeDetailResponse` ou `404` |
| `GET` | `/v1/themes` | Liste des thèmes avec compteur d'épisodes publiés | `ThemeListResponse` |
| `GET` | `/v1/search` | Recherche sur titre, résumé, intervenant, notions | `?q=<query>&limit=20` → `SearchResponse` (épisodes + notions liées) |
| `GET` | `/media/{path:path}` | Distribution des médias publiés en local ou en test | `200`, `206`, `304`, `400` (plage invalide), `404`, `416` (plage indisponible) |
| `HEAD` | `/media/{path:path}` | En-têtes du média autorisé, sans corps | `200`, `304` ou `404` selon disponibilité et validation |

## 3. Projections publiques et pagination

| Réponse | Champs |
|---|---|
| `SanctuaryResponse` | `featured_episode` et `quote` éventuellement nuls, `recent_episodes` (jusqu’à cinq autres épisodes) |
| `EpisodeListResponse` | `episodes`, `limit`, `offset`, `total` après filtrage |
| `EpisodeDetailResponse` | `episode` de type `EpisodeDetail` |
| `ThemeListResponse` | `themes`, avec `episode_count` des seuls épisodes publiés par thème |
| `SearchResponse` | `episodes`, `related_concepts` (jusqu’à vingt notions, dédupliquées) |

Un résumé inclut les URL et données nécessaires à l’écoute. Le détail ajoute
`argument`, `concepts` et `questions`. Les dates sont sérialisées en UTC et
les durées en secondes entières positives.

La pagination utilise `limit` de 1 à 50 (20 par défaut) et `offset` de 0
à 1 000 000 (0 par défaut). Le filtre `theme` désigne le slug du thème. Les
épisodes sont triés par date de publication décroissante, puis par slug
croissant en cas d’égalité. Pour le Sanctuaire, l’épisode publié le plus récent
sert de repli si aucun épisode publié n’est mis en avant. La recherche accepte
`q` de 1 à 100 caractères et requiert au moins un terme alphanumérique. Tous
les termes doivent correspondre parmi le titre, le résumé, l’intervenant ou les
notions. La comparaison ignore la casse et les accents.

## 4. Médias et requêtes conditionnelles

Un média local est servi avec `Cache-Control: no-cache`, `ETag` et `Last-Modified`. Un `If-None-Match` correspondant renvoie `304` sans corps, après validation de la visibilité et de la disponibilité du média. Sur `GET`, une plage `bytes` valide produit `206`. Un `If-Range` obsolète entraîne l’envoi du fichier complet. Une unité de plage inconnue est ignorée. `HEAD` retourne les métadonnées du fichier et ignore `Range`. [Contrat du stockage média](media-storage.md).

## 5. Exemple de réponse `GET /v1/episodes/les-frontieres-de-la-conscience`

Exemple issu du catalogue de démonstration local. Les clés de média
comportent un identifiant de publication qui varie à chaque génération.

```json
{
  "episode": {
    "id": "les-frontieres-de-la-conscience",
    "slug": "les-frontieres-de-la-conscience",
    "number": 2,
    "title": "Les frontières de la conscience",
    "summary": "Ce qui échappe à notre attention aide à comprendre la forme de notre expérience consciente.",
    "speaker": "Noema (démonstration fictive)",
    "theme": {
      "id": "conscience",
      "slug": "conscience-esprit",
      "name": "Conscience & Esprit"
    },
    "duration_seconds": 12,
    "audio_url": "http://127.0.0.1:8000/media/audio/les-frontieres-de-la-conscience/v37995d18dec04c068e6bb3a5365bc282/les-frontieres-de-la-conscience.m4a",
    "audio_mime_type": "audio/mp4",
    "cover_url": "http://127.0.0.1:8000/media/covers/les-frontieres-de-la-conscience/v37995d18dec04c068e6bb3a5365bc282/cover-800.webp",
    "cover_alt": "Composition géométrique dans les tons obsidienne, sauge, sable et ivoire.",
    "published_at": "2026-12-02T08:00:00Z",
    "is_featured": false,
    "argument": "Un seuil de perception ne fournit pas à lui seul une frontière de la conscience. Il invite à distinguer ce qui apparaît de ce que nous savons en dire.",
    "concepts": ["Conscience", "Perception"],
    "questions": ["Ce que nous ne savons pas décrire est-il nécessairement inconscient ?"]
  }
}
```
