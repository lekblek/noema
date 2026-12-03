# Modèle de domaine (Domain Model)

```mermaid
classDiagram
    class Theme {
        +String id
        +String slug
        +String name
        +String description
        +int sortOrder
        +int episodeCount
    }

    class Episode {
        +String id
        +String slug
        +int number
        +String title
        +String summary
        +String argument
        +String speaker
        +String themeId
        +List~String~ concepts
        +List~String~ questions
        +int durationSeconds
        +String audioKey
        +String coverKey
        +String coverAlt
        +String audioMimeType
        +int audioSizeBytes
        +DateTime publishedAt
        +bool isFeatured
        +EpisodeStatus status
    }

    class EditorialQuote {
        +String id
        +String text
        +String attribution
        +bool isActive
    }

    class PlaybackProgress {
        +String episodeId
        +int positionMs
        +int durationMs
        +bool completed
        +DateTime updatedAt
    }

    Theme "1" <-- "0..*" Episode : categorizes
    Episode "1" -- "0..1" PlaybackProgress : tracked locally
```

## Règles métier du domaine

- Un `Episode` publié (`status == published`) possède obligatoirement un `durationSeconds > 0`, un `themeId` valide, une clé `audioKey` et une clé `coverKey` vérifiées.
- Au plus un épisode publié est marqué `isFeatured = true`. Le Sanctuaire se replie sur le plus récent publié.
- Le slug d'un épisode (`ex: les-frontieres-de-la-conscience`) est unique et immuable après publication afin de garantir la pérennité des liens partagés.
- `PlaybackProgress` appartient exclusivement au domaine client mobile et n'est jamais synchronisé vers un serveur.

## Cycle de vie local

Les états `draft` et `archived` restent hors des projections publiques. Un brouillon peut être incomplet. Un épisode `published` exige un thème référencé, une date avec fuseau horaire et deux médias renseignés. Le modèle normalise la date en UTC.

La date de publication ordonne le catalogue. La visibilité dépend de l’état enregistré.

La commande `publish` ajoute au catalogue un nouvel épisode directement en état `published`. Elle décline les slugs existants, y compris brouillons et archives. Les transitions d’un épisode déjà enregistré, comme l’archivage, relèvent d’un futur workflow éditorial. [Point de visibilité et récupération](audio-publication.md).
