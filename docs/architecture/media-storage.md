# Stockage et distribution des médias

## 1. Abstraction `MediaStorage`

L'interface `MediaStorage` isole le backend et l'outil de publication de l'emplacement physique des médias :

- `put_object(key: str, source_path: Path, content_type: str, cache_control: str) -> str`
- `exists(key: str) -> bool`
- `resolve_public_url(key: str) -> str`
- `delete_object(key: str) -> None` (pour rollback en cas d'échec de publication)

## 2. Implémentations

| Environnement | Adaptateur | Distribution |
| :--- | :--- | :--- |
| **Local / Tests** | `LocalMediaStorage` | Écrit sous `LOCAL_MEDIA_ROOT` (`./storage/media/`). FastAPI sert `/media/{key}` avec support `Range` et en-têtes `Cache-Control`. |
| **Cloud (Prod / Staging)** | `GcsMediaStorage` | Téléverse dans un bucket GCS dédié (`GCS_MEDIA_BUCKET`). Distribution **directe** par HTTPS depuis GCS (ou Cloud CDN devant GCS), sans passer par Cloud Run. |

## 3. Convention de nommage des clés et cache

- **Audio** : `audio/{slug}/v{version}/{slug}.m4a` (ou `.mp3`)
- **Couverture** : `covers/{slug}/v{version}/cover-800.webp`
- **Immutabilité** : versionner le préfixe `v{n}` (ou hash court du contenu) lors d'un remplacement d'audio/couverture permet de servir les fichiers avec `Cache-Control: public, max-age=31536000, immutable` sans invalidation manuelle complexe.
- **CORS sur GCS** : autoriser uniquement `GET`, `HEAD` avec exposition des en-têtes `Content-Range`, `Content-Length`, `Accept-Ranges` si lecture web/outils de diagnostic.
