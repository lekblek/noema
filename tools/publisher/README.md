# Publier des podcasts Noema

Le CLI privé prépare les épisodes et les publie dans le catalogue JSON local.
Le serveur FastAPI peut rester en marche. Il découvre le nouvel épisode dès
que les deux médias ont été vérifiés et que le catalogue a été remplacé.

## Installer sur Windows

Depuis la racine du dépôt, dans PowerShell.

```powershell
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
uv sync --project tools/publisher
ffmpeg -version
ffprobe -version
uv run --project tools/publisher noema-publish --help
```

FFmpeg et FFprobe doivent être sur le `PATH`. Des chemins absolus peuvent
aussi être renseignés dans `FFMPEG_BIN` et `FFPROBE_BIN`. Le CLI et le backend
lisent le `.env` à la racine. Les variables PowerShell de la session priment
et les chemins du catalogue et du stockage relatifs partent de la racine du
monorepo.

## Parcours de publication

1. Exporter un audio que vous êtes autorisé à publier, depuis NotebookLM ou
   une autre source. Le fichier doit durer plus de 10 secondes et être au
   format WAV, FLAC, MP3, M4A ou AAC.
2. Préparer une couverture PNG, JPEG ou WebP d’au moins 600 × 600 pixels.
   Utiliser un dossier par épisode, avec un seul fichier audio et une seule
   couverture.
3. Copier le [modèle YAML](../../content/templates/episode.yaml) dans ce
   dossier. Renseigner le titre, l’argument, l’intervenant et les autres
   champs éditoriaux. Utiliser un slug unique en minuscules ASCII avec des
   tirets, le champ `id` d’un thème existant et une date ISO 8601 avec fuseau
   horaire. Le CLI dérive l’identifiant du slug. Placer les brouillons privés
   sous `content/inbox/`, exclu de Git.
4. Initialiser le référentiel si nécessaire. Préparer un fichier
   `content/inbox/themes.yaml` contenant les thèmes réels. Le
   [référentiel de démonstration](../../data/seed/themes.yaml) illustre le
   format. Remplacer ses textes fictifs et retirer sa citation de
   démonstration avant de l’utiliser pour un catalogue éditorial.
5. Valider, simuler puis publier depuis la racine du dépôt.

```powershell
$dossier = 'content/inbox/illusion-du-moi'
if (Test-Path -LiteralPath $dossier) { throw 'Ce dossier éditorial existe déjà.' }
New-Item -ItemType Directory -Force -Path $dossier | Out-Null
Copy-Item content/templates/episode.yaml content/inbox/illusion-du-moi/episode.yaml
Copy-Item 'C:\Mes exports\episode.mp3' content/inbox/illusion-du-moi/audio.mp3
Copy-Item 'C:\Mes exports\couverture.png' content/inbox/illusion-du-moi/cover.png

# Après avoir rempli les métadonnées et préparé les thèmes
uv run --project tools/publisher noema-publish seed-themes content/inbox/themes.yaml
uv run --project tools/publisher noema-publish validate content/inbox/illusion-du-moi
uv run --project tools/publisher noema-publish publish content/inbox/illusion-du-moi --dry-run
uv run --project tools/publisher noema-publish publish content/inbox/illusion-du-moi
```

6. Dans un second terminal à la racine du dépôt, démarrer l’API avec
   `uv run --project backend python -m app` si elle n’est pas déjà en marche.
   Dans [Swagger](http://127.0.0.1:8000/docs), essayer
   `GET /v1/episodes/{slug}` avec le slug publié. Ouvrir l’`audio_url` dans
   le navigateur pour écouter le média.

```powershell
$episode = (Invoke-RestMethod 'http://127.0.0.1:8000/v1/episodes/illusion-du-moi').episode
curl.exe -sS -D - -o NUL -H 'Range: bytes=0-1023' $episode.audio_url
Invoke-WebRequest -Uri $episode.cover_url
```

`validate` inspecte et décode des copies privées des médias sources. La copie
applique les plafonds de taille et détecte certaines modifications en cours de
lecture. `publish --dry-run` exécute aussi le traitement et vérifie les médias
finaux dans un répertoire temporaire. Le résultat décrit la publication prévue. Renseigner
`PUBLISHER_API_BASE_URL` pour afficher le lien vers la fiche de l’épisode.

| Code | Signification |
|---|---|
| `0` | Validation, simulation ou écriture réussie |
| `2` | Usage incorrect, métadonnées ou fichier source invalide |
| `3` | Conflit, thème absent, catalogue indisponible ou délai d’attente du verrou |
| `4` | FFmpeg ou FFprobe indisponible, délai de traitement, média rejeté ou sortie non conforme |
| `5` | Erreur de stockage, de catalogue ou de récupération locale |

## Catalogue de démonstration isolé

```powershell
uv run --project tools/publisher noema-demo
```

La commande utilise les sources de démonstration du dépôt installé avec `uv sync`.
Elle crée un dossier temporaire dédié, génère les médias et publie
les cinq épisodes. Coller les deux lignes PowerShell affichées pour
`LOCAL_CATALOG_PATH` et `LOCAL_MEDIA_ROOT` dans le terminal où sera lancé
le backend. Pour choisir l’emplacement, passer `--output` avec un nouveau
répertoire dédié. Les pistes sont des signaux synthétiques et les couvertures
sont des compositions géométriques originales.
[Contenu de démonstration](../../data/seed/README.md).

## Vérifier le CLI

Depuis `tools/publisher/`.

```powershell
uv sync
uv lock --check
uv run ruff check .
uv run ruff format --check .
uv run pyright
uv run pytest
uv audit --locked
```

Les tests média appellent réellement FFmpeg et FFprobe. Le
[document d’architecture](../../docs/architecture/audio-publication.md)
décrit les limites de fichiers, le format produit et la stratégie de reprise.
