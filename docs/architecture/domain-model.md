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
        +String mimeType
        +int fileSizeBytes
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
        +int positionSeconds
        +int durationSeconds
        +bool completed
        +DateTime updatedAt
    }

    Theme "1" <-- "0..*" Episode : categorizes
    Episode "1" -- "0..1" PlaybackProgress : tracked locally
```

## Règles métier du domaine

- Un `Episode` publié (`status == published`) possède obligatoirement un `durationSeconds > 0`, un `themeId` valide, une clé `audioKey` et une clé `coverKey` vérifiées.
- Un seul épisode à la fois est marqué `isFeatured = true` (sinon repli sur le plus récent publié).
- Le slug d'un épisode (`ex: les-frontieres-de-la-conscience`) est unique et immuable après publication afin de garantir la pérennité des liens partagés.
- `PlaybackProgress` appartient exclusivement au domaine client mobile et n'est jamais synchronisé vers un serveur.
