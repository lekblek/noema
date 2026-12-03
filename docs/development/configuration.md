# Référence de configuration

Le backend et le publisher lisent d’abord les variables du processus, puis le `.env` du projet. Dans le checkout éditable, les chemins relatifs partent de la racine du dépôt. Avec une installation wheel du backend isolée du checkout, le répertoire de travail fournit cette base. [Exemple de configuration](../../.env.example).

## Exécution actuelle

| Variable | Valeur par défaut du code | Portée |
| --- | --- | --- |
| `NOEMA_ENV` | `local` | `local` et `test` exposent Swagger, OpenAPI et les médias locaux. `staging` et `prod` désactivent ces routes. Le publisher local accepte `local` ou `test`. |
| `NOEMA_APP_NAME`, `NOEMA_API_VERSION` | `Noema`, `v1` | Métadonnées API. La version actuelle accepte `v1`. |
| `NOEMA_LOG_LEVEL`, `NOEMA_LOG_FORMAT` | `INFO`, `pretty` en local/test, `json` ailleurs | Les formats explicites sont `pretty` et `json`. |
| `BACKEND_HOST`, `BACKEND_PORT` | `127.0.0.1`, `8000` | Liaison de `python -m app`. En lancement direct, fournir les options hôte et port à Uvicorn. |
| `CORS_ALLOWED_ORIGINS` | Vide | Origines HTTP(S) explicites séparées par des virgules pour les clients web. |
| `CATALOG_REQUESTS_PER_MINUTE` | `600` | Budget par processus pour les lectures catalogue. |
| `CATALOG_BACKEND`, `MEDIA_STORAGE_BACKEND` | `json`, `local` | Seuls adaptateurs disponibles dans le code actuel. |
| `LOCAL_CATALOG_PATH`, `LOCAL_MEDIA_ROOT` | `data/local/catalog.json`, `storage/media` | Catalogue et média à partager entre l’API et le publisher. |
| `PUBLIC_MEDIA_BASE_URL` | `http://127.0.0.1:8000/media` | URL HTTP(S) absolue se terminant par `/media`, accessible depuis le client. |

Le profil de journalisation et la présence des routes de développement s’appliquent indépendamment du choix futur de stockage cloud. [Réseau local de développement](local-environment.md).

## Publisher

| Variable | Valeur par défaut du code | Portée |
| --- | --- | --- |
| `FFMPEG_BIN`, `FFPROBE_BIN` | `ffmpeg`, `ffprobe` | Nom d’exécutable trouvé dans le `PATH`, ou chemin absolu. |
| `PUBLISHER_AUDIO_BITRATE`, `PUBLISHER_AUDIO_SAMPLE_RATE` | `128k`, `44100` | Valeurs d’encodage fixes du pipeline actuel. |
| `PUBLISHER_MAX_AUDIO_MB`, `PUBLISHER_MAX_COVER_MB` | `250`, `10` | Taille source en Mio, bornée respectivement à 2 048 et 50. |
| `PUBLISHER_MEDIA_TIMEOUT_SECONDS` | `900` | Délai par invocation FFmpeg/FFprobe, borné à 7 200 s. |
| `PUBLISHER_LOCK_TIMEOUT_SECONDS` | `30` | Délai du verrou d’écriture, borné à 300 s. |
| `PUBLISHER_API_BASE_URL` | Non défini dans le code | URL absolue se terminant par `/v1`, utilisée pour afficher le lien d’une fiche. |

## Configuration à venir

`GCP_PROJECT_ID`, `GCP_REGION`, `GCS_MEDIA_BUCKET` et `FIRESTORE_COLLECTION_PREFIX` décrivent la cible cloud. Les adaptateurs cloud seront introduits en phase 07. Pour Flutter, `NOEMA_API_BASE_URL` sera une constante passée via `--dart-define`. [Passation Flutter](phase-03-handoff.md).
