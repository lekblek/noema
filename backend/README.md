# Backend Noema

API éditoriale FastAPI en lecture seule. La version locale sert le catalogue
JSON et les médias des épisodes publiés. Le contrat [OpenAPI](openapi.json)
est commun au backend et aux futurs clients.

## Démarrer sur Windows

Depuis la racine du dépôt, dans PowerShell.

```powershell
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
Set-Location backend
uv sync
uv run python -m app
```

Par défaut, Uvicorn écoute sur `127.0.0.1:8000`. La [documentation Swagger](http://127.0.0.1:8000/docs)
fonctionne hors ligne. Le catalogue initial est vide tant que
`data/local/catalog.json` est absent. Dans un second terminal PowerShell, lancer
`Invoke-RestMethod http://127.0.0.1:8000/health/ready` et
`Invoke-RestMethod http://127.0.0.1:8000/v1/sanctuary`.

| Variable | Valeur locale par défaut |
|---|---|
| `NOEMA_ENV` | `local`, active Swagger, le JSON OpenAPI et la distribution des médias |
| `BACKEND_HOST` / `BACKEND_PORT` | `127.0.0.1` / `8000` |
| `LOCAL_CATALOG_PATH` | `data/local/catalog.json` |
| `LOCAL_MEDIA_ROOT` | `storage/media` |
| `PUBLIC_MEDIA_BASE_URL` | `http://127.0.0.1:8000/media` |
| `CORS_ALLOWED_ORIGINS` | Vide. Renseigner des origines web explicites séparées par des virgules si nécessaire. |
| `CATALOG_REQUESTS_PER_MINUTE` | `600` par processus pour les lectures `/v1/` |
| `NOEMA_LOG_FORMAT` | `pretty` en local, `json` par défaut hors développement |

Les variables du processus priment sur celles du `.env` racine. Les chemins
relatifs partent de la racine du monorepo. Les modes `staging` et `prod`
désactivent les routes de développement. Les adaptateurs de production sont
prévus en phase 07.

## Publier ou essayer les données de démonstration

Le [CLI privé](../tools/publisher/README.md) et l’API partagent le même
catalogue et le même stockage local. Il est possible de publier les cinq
épisodes synthétiques avec `uv run --project tools/publisher noema-demo`
depuis la racine. Le catalogue devient consultable sans redémarrer Uvicorn.

Pour exercer les fixtures rapides du backend seul, utiliser le parcours
ci-dessous.

Dans un terminal PowerShell depuis `backend/`, générer un catalogue fictif et
des médias synthétiques dans un dossier temporaire dédié.

```powershell
$demo = Join-Path ([IO.Path]::GetTempPath()) ('noema-demo-' + [guid]::NewGuid().ToString('N'))
uv run python -m tests.demo_data $demo
$env:LOCAL_CATALOG_PATH = Join-Path $demo 'catalog.json'
$env:LOCAL_MEDIA_ROOT = Join-Path $demo 'media'
$env:PUBLIC_MEDIA_BASE_URL = 'http://127.0.0.1:8000/media'
uv run python -m app
```

Depuis un autre terminal, interroger le catalogue puis demander les premiers
octets de l’audio. Fermer le terminal du serveur après la démonstration pour
abandonner les variables de session.

```powershell
Invoke-RestMethod 'http://127.0.0.1:8000/v1/search?q=memoire'
$episode = (Invoke-RestMethod 'http://127.0.0.1:8000/v1/sanctuary').featured_episode
curl.exe -sS -D - -o NUL -H "Range: bytes=0-1023" $episode.audio_url
```

Voir le [guide de connexion Android](../docs/development/local-environment.md#accès-depuis-android)
et les [sources des médias de test](tests/fixtures/README.md).

## Vérifier et exporter

```powershell
uv run ruff check .
uv run ruff format --check .
uv run pyright
uv run pytest
uv run python -m app.export_openapi
```

La suite vérifie l’identité entre le JSON suivi dans le dépôt et celui servi
par l’application. Le [contrat REST](../docs/architecture/api-design.md) et
l’[architecture backend](../docs/architecture/backend-architecture.md)
décrivent les modules et les projections publiques.
