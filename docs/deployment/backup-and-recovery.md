# Sauvegarde et reprise

## Sauvegarde locale

Conserver trois éléments : le catalogue JSON, la racine média correspondante et les sources éditoriales. Les contenus de `content/inbox/`, le catalogue local et les médias publiés sont des données opérateur. Placer leur sauvegarde privée sur un volume distinct.

Suspendre les opérations d’écriture pendant la copie. L’API peut continuer de lire. Sauvegarder le catalogue et la racine média au même point dans le temps. Copier à part les sources nécessaires à une republication. Vérifier les deux médias référencés par chaque épisode publié avant de retenir la copie.

Depuis la racine, cet exemple couvre les **chemins par défaut**. Adapter les chemins source si la [configuration](../development/configuration.md) les redéfinit.

~~~powershell
$noemaBackup = Join-Path 'D:\Sauvegardes' ("noema-" + (Get-Date -Format 'yyyyMMdd-HHmmss'))
New-Item -ItemType Directory -Path $noemaBackup -ErrorAction Stop | Out-Null
Copy-Item -LiteralPath 'data/local/catalog.json' -Destination (Join-Path $noemaBackup 'catalog.json') -ErrorAction Stop
Copy-Item -LiteralPath 'storage/media' -Destination (Join-Path $noemaBackup 'media') -Recurse -ErrorAction Stop
~~~

## Vérifier une restauration isolée

1. Préparer un répertoire neuf et y copier `catalog.json` et `media/` depuis la même sauvegarde. Conserver la sauvegarde intacte.
2. Dans une session PowerShell dédiée, définir `LOCAL_CATALOG_PATH` et `LOCAL_MEDIA_ROOT` vers la copie restaurée.
3. Depuis la racine, exécuter cette vérification. Elle lit l’instantané avec le dépôt réel et vérifie les signatures média par l’adaptateur local.

~~~powershell
@'
from app.catalog.local_repo import LocalJsonCatalogRepository
from app.core.config import Settings
from app.media.local_storage import LocalMediaStorage

settings = Settings()
if not settings.local_catalog_path.is_file():
    raise SystemExit("Catalogue absent")

snapshot = LocalJsonCatalogRepository(settings.local_catalog_path).read()
storage = LocalMediaStorage(settings.local_media_root, settings.public_media_base_url)
published = [episode for episode in snapshot.episodes if episode.status == "published"]
missing = [
    episode.slug
    for episode in published
    if not all(key and storage.exists(key) for key in (episode.audio_key, episode.cover_key))
]
if missing:
    raise SystemExit(f"Épisodes avec média absent ou invalide : {', '.join(missing)}")
print(f"Catalogue valide, {len(published)} épisodes publiés avec leurs médias")
'@ | uv run --project backend python -
~~~

Démarrer l’API sur la copie et vérifier `/health/ready`, le catalogue et un `GET` média avec `Range: bytes=0-1023`. Pour basculer, arrêter les processus d’écriture et redémarrer l’API et le publisher avec les deux chemins de la copie validée. L’ancien catalogue et sa racine média forment la paire de retour arrière.

## Incident pendant la publication

| État observé | Action |
| --- | --- |
| La commande échoue et la fiche renvoie `404` | Vérifier qu’aucune écriture concurrente n’est en cours et que les chemins configurés sont ceux de l’opération. Corriger la cause puis relancer. |
| La commande a été interrompue mais la fiche et les médias répondent | Vérifier la fiche et les médias. Un slug déjà publié est protégé contre un second ajout. |
| Un journal subsiste après un arrêt brutal | Conserver le journal dans `.<nom-du-catalogue>.publication/`. La prochaine écriture valide par `publish` ou `seed-themes` reprend le journal sous verrou. Elle préserve les clés référencées par le catalogue et retire les objets non référencés déclarés par le journal. |
| Le journal est invalide ou désigne une autre racine média | Suspendre les écritures et conserver le journal ainsi que la paire catalogue/médias pour diagnostic. Corriger la configuration ou restaurer une copie vérifiée. |
| Le catalogue est illisible ou plusieurs épisodes ont perdu leurs médias | Retirer cette paire du service et valider une restauration isolée. |

La récupération transactionnelle locale et ses limites sont décrites dans le [pipeline de publication](../architecture/audio-publication.md#publication-et-récupération).

## Cible cloud

En phase 07, répéter la restauration des exports Firestore et des versions d’objets Cloud Storage, puis le retour vers une révision Cloud Run précédente. Fixer les objectifs de perte de données, le délai de restauration et la rétention avec l’infrastructure et le budget autorisés. [Architecture cloud cible](google-cloud.md).
