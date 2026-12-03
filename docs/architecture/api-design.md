# Conception de l'API REST (`/v1/`)

## 1. Conventions générales

- **Préfixe de version** : `/v1`
- **Format** : `application/json; charset=utf-8`
- **Cache HTTP** : `ETag` / `Cache-Control: public, max-age=60` sur les endpoints de catalogue public.
- **Documentation interactive** : OpenAPI (`/openapi.json`, `/docs` en dev).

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
| `GET` | `/media/{path:path}` | *(Local dev uniquement)* Distribution média avec `Range` | `200` ou `206 Partial Content` |

## 3. Exemple de contrat `EpisodeSummary` / `EpisodeDetail`

```json
{
  "id": "ep-017",
  "slug": "les-frontieres-de-la-conscience",
  "number": 17,
  "title": "Les frontières de la conscience",
  "summary": "L'énigme de l'expérience subjective face aux neurosciences.",
  "argument": "Comment un réseau de neurones silencieux engendre-t-il...",
  "speaker": "Prof. Marc-Antoine Delacroix, philosophe de l'esprit",
  "theme": {
    "id": "conscience",
    "slug": "conscience-esprit",
    "name": "Conscience & Esprit"
  },
  "concepts": ["Phénoménologie", "Attention", "Intériorité"],
  "questions": [
    "L'expérience vécue est-elle réductible à un état cérébral ?"
  ],
  "duration_seconds": 2530,
  "audio_url": "https://storage.googleapis.com/<bucket>/audio/ep-017/episode.m4a",
  "audio_mime_type": "audio/mp4",
  "cover_url": "https://storage.googleapis.com/<bucket>/covers/ep-017/cover.webp",
  "cover_alt": "Pochette Les frontières de la conscience",
  "published_at": "2026-11-18T08:00:00Z",
  "is_featured": false
}
```
