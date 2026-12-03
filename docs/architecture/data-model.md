# Modèle de données (Data Model)

## 1. Firestore (Production) & Catalogue JSON (Local)

### Collection `noema_themes` (`themes[]` en JSON)
| Champ | Type | Contrainte |
| :--- | :--- | :--- |
| `id` | `string` | Clé primaire (ex. `conscience`) |
| `slug` | `string` | Unique, URL-safe |
| `name` | `string` | Ex. `Conscience & Esprit` |
| `description` | `string` | Description courte |
| `sort_order` | `int` | Ordre d'affichage éditorial |

### Collection `noema_episodes` (`episodes[]` en JSON)
| Champ | Type | Contrainte |
| :--- | :--- | :--- |
| `id` | `string` | UUID ou slug canonique |
| `slug` | `string` | Index unique |
| `number` | `int` | Numéro séquentiel (`>= 1`) |
| `title` | `string` | Titre éditorial |
| `summary` | `string` | Résumé court (1–2 phrases) |
| `argument` | `string` | Argument philosophique complet |
| `speaker` | `string` | Nom / qualité de l'intervenant |
| `theme_id` | `string` | Référence vers `themes.id` |
| `concepts` | `array<string>` | Notions philosophiques indexées |
| `questions` | `array<string>` | Questions abordées |
| `duration_seconds` | `int` | Durée exacte issue de `ffprobe` |
| `audio_key` | `string` | Clé objet (ex. `audio/ep-17/episode.m4a`) |
| `cover_key` | `string` | Clé objet (ex. `covers/ep-17/cover.webp`) |
| `cover_alt` | `string` | Description alternative accessibilité |
| `audio_mime_type` | `string` | `audio/mp4` ou `audio/mpeg` |
| `audio_size_bytes` | `int` | Taille octets |
| `published_at` | `timestamp` / ISO-8601 | Date de publication |
| `is_featured` | `bool` | Épisode mis en avant au Sanctuaire |
| `status` | `string` | `draft` \| `published` \| `archived` |

### Collection `noema_quotes` (`quotes[]` en JSON)
- `id`, `text`, `attribution`, `is_active` (`bool`).

Le document JSON local contient les tableaux `themes`, `episodes` et
`quotes`. Les identifiants et slugs sont uniques dans chaque collection.
Chaque épisode référence un thème existant. Un brouillon peut omettre ses
médias et sa date de publication. Pour un épisode publié, la durée et la
taille sont positives, les clés et le MIME audio sont cohérents, le texte
alternatif est renseigné et la date contient un fuseau horaire. Elle est
normalisée en UTC. L’instantané accepte au maximum un épisode publié mis en
avant et une citation active.

## 2. Base locale mobile (Drift / SQLite + SharedPreferences)

### Table SQLite `cached_episodes`
Stocke la dernière projection JSON des épisodes et thèmes (`payload_json`, `cached_at`) pour permettre le fonctionnement hors-ligne du catalogue déjà consulté.

### Table SQLite `playback_progress`
| Colonne | Type | Description |
| :--- | :--- | :--- |
| `episode_id` | `TEXT PRIMARY KEY` | Identifiant de l'épisode |
| `position_ms` | `INTEGER NOT NULL` | Position en millisecondes |
| `duration_ms` | `INTEGER NOT NULL` | Durée connue en millisecondes |
| `completed` | `INTEGER NOT NULL` | `0` ou `1` (>= 95 % écouté ou fin atteinte) |
| `updated_at` | `INTEGER NOT NULL` | Timestamp epoch ms |

### `SharedPreferences`
- `theme_mode` (`dark` | `light` | `system`, défaut `dark`)
- `default_playback_speed` (`double`, défaut `1.0`)
- `continuous_playback` (`bool`, défaut `false`)
- `last_active_episode_id` (`String?`)
