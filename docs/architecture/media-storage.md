# Stockage et distribution des médias

## 1. Abstraction `MediaStorage`

L’interface `MediaStorage` soustrait le backend aux détails du stockage.
Le service catalogue produit les URL. Le routeur média local vérifie les références publiées et sert les fichiers trouvés par l’adaptateur. Le publisher de la phase 02 écrit les objets sous verrou.

- `put_object(key: str, source_path: Path, content_type: str) -> str`
- `exists(key: str) -> bool`
- `resolve_public_url(key: str) -> str`
- `delete_object(key: str) -> None` (pour rollback en cas d'échec de publication)

## 2. Implémentations

| Environnement | Adaptateur | Distribution |
| :--- | :--- | :--- |
| **Local / Tests** | `LocalMediaStorage` | Lit et écrit sous `LOCAL_MEDIA_ROOT` (`./storage/media/`). FastAPI sert `/media/{key}` avec `Range` et `Cache-Control: no-cache`. |
| **Cloud cible (production et staging)** | `GcsMediaStorage` | Téléverse dans un bucket GCS dédié (`GCS_MEDIA_BUCKET`). Distribution **directe** par HTTPS depuis GCS (ou Cloud CDN devant GCS), sans passer par Cloud Run. |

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
- **Immutabilité dans GCS** : versionner le préfixe `v{n}` (ou identifiant immuable de publication en local) lors d'un remplacement d'audio/couverture permet de servir les fichiers avec `Cache-Control: public, max-age=31536000, immutable` sans invalidation manuelle complexe.
- **CORS sur GCS** : autoriser uniquement `GET`, `HEAD` avec exposition des en-têtes `Content-Range`, `Content-Length`, `Accept-Ranges` si lecture web/outils de diagnostic.

## 4. Consultation HTTP locale

Revalider l’objet avec `If-None-Match`. `GET` et `HEAD` renvoient `304` lorsque le validateur correspond après les contrôles de publication et de présence sur disque. `HEAD` ignore `Range` et renvoie les en-têtes sans corps. Pour `GET`, une demande de plage peut être assortie de `If-Range`. Ces règles permettent de reprendre une lecture sans combiner les octets de deux versions. [Statuts et en-têtes](api-design.md).
