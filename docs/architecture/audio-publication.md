# Pipeline de publication privée des podcasts (`tools/publisher`)

## 1. Principes

La publication des épisodes est **strictement privée** : aucun formulaire web public, aucun endpoint d'upload exposé sur l'API FastAPI. L'éditeur exécute un CLI Python reproductible sur son poste (ou en pipeline privé).

## 2. Entrées attendues d'un épisode

Un répertoire source contenant :
- `episode.yaml` ou `episode.json` : `slug`, `number`, `title`, `summary`, `argument`, `speaker`, `theme_id`, `concepts`, `questions`, `cover_alt`, `is_featured`, `published_at`.
- `audio.*` (`.wav`, `.flac`, `.mp3`, `.m4a`, `.aac`).
- `cover.*` (`.png`, `.jpg`, `.jpeg`, `.webp`).

## 3. Étapes de la pipeline

1. **Validation des métadonnées** : validation stricte via Pydantic (formats slug, longueurs, thème existant).
2. **Inspection audio (`ffprobe`)** : vérification du flux audio réel (présence d'un stream `codec_type == "audio"`, durée > 10s, absence de corruption).
3. **Normalisation & transcodage (`ffmpeg`)** :
   - Normalisation loudness **EBU R128** (`loudnorm=I=-16:TP=-1.5:LRA=11`) pour une homogénéité confortable d'écoute d'un épisode à l'autre.
   - Encodage **AAC-LC `128 kbps`**, `44100 Hz`, stéréo/mono adapté, avec `-movflags +faststart` en `.m4a`.
   - Extraction de la durée exacte finale via `ffprobe` sur le fichier produit.
4. **Traitement de la couverture (Pillow)** :
   - Vérification de la signature réelle d'image et des dimensions minimales (`>= 600×600px`).
   - Suppression de toutes les métadonnées EXIF/GPS, recadrage carré centré `800×800px`, export en WebP (qualité 85).
5. **Publication atomique** :
   - Upload de l'audio et de la couverture vers `MediaStorage` (local ou GCS).
   - En cas d'échec à une étape, suppression des objets déjà déposés lors de cette exécution.
   - Écriture/mise à jour de l'épisode dans `CatalogRepository` (`catalog.json` atomique via fichier temporaire + `os.replace`, ou transaction Firestore).

## 4. Commandes CLI cibles

- `uv run noema-publish validate <dossier>` : contrôle à blanc sans écriture.
- `uv run noema-publish publish <dossier> [--dry-run]` : exécute la pipeline complète.
- `uv run noema-publish seed-themes <themes.yaml>` : synchronise le référentiel des thèmes et citations.
