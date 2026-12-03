# Stockage et distribution des médias

## 1. Abstraction `MediaStorage`

L’interface `MediaStorage` soustrait le backend aux détails du stockage.
La phase 01 couvre les opérations de lecture (`exists` et
`resolve_public_url`). Le port cible de publication ajoute les opérations
d’écriture et de suppression en phase 02.

- `put_object(key: str, source_path: Path, content_type: str, cache_control: str) -> str`
- `exists(key: str) -> bool`
- `resolve_public_url(key: str) -> str`
- `delete_object(key: str) -> None` (pour rollback en cas d'échec de publication)

## 2. Implémentations

| Environnement | Adaptateur | Distribution |
| :--- | :--- | :--- |
| **Local / Tests** | `LocalMediaStorage` | Lit sous `LOCAL_MEDIA_ROOT` (`./storage/media/`). FastAPI sert `/media/{key}` avec `Range` et `Cache-Control: no-cache`. |
| **Cloud (Prod / Staging)** | `GcsMediaStorage` | Téléverse dans un bucket GCS dédié (`GCS_MEDIA_BUCKET`). Distribution **directe** par HTTPS depuis GCS (ou Cloud CDN devant GCS), sans passer par Cloud Run. |

En local, la route vérifie sur chaque requête que la clé exacte est référencée
par au moins un épisode publié. La cible doit être un fichier régulier dans la
racine configurée, sans alias par lien symbolique ni jonction. Le type MIME
provient d’une liste autorisée et une signature courte est contrôlée à la
lecture. Conserver les fichiers de travail et privés hors du stockage exposé
et limiter les droits d’écriture sur ce répertoire aux outils de confiance.
Les validations complètes de conteneur et la normalisation relèvent de la
publication privée.

## 3. Convention de nommage des clés et cache

- **Audio** : `audio/{slug}/v{version}/{slug}.m4a` (ou `.mp3`)
- **Couverture** : `covers/{slug}/v{version}/cover-800.webp`
- **Immutabilité dans GCS** : versionner le préfixe `v{n}` (ou hash court du contenu) lors d'un remplacement d'audio/couverture permet de servir les fichiers avec `Cache-Control: public, max-age=31536000, immutable` sans invalidation manuelle complexe.
- **CORS sur GCS** : autoriser uniquement `GET`, `HEAD` avec exposition des en-têtes `Content-Range`, `Content-Length`, `Accept-Ranges` si lecture web/outils de diagnostic.
