# Passation vers la phase 03 Flutter

## Point de départ

Le backend, le publisher et les médias synthétiques sont disponibles en local. La phase 03 introduit le projet Flutter, les thèmes et les composants du design system. Le câblage réseau et les écrans éditoriaux sont prévus en phase 04. La lecture native, les contrôles système et les tests sur appareil appartiennent aux phases 05 et 06. [Feuille de route détaillée](../roadmap/steps.md).

Pour le code mobile à venir, prendre comme références l’[architecture feature-first et Riverpod](../decisions/ADR-002-flutter-feature-first-riverpod-gorouter.md), la [persistance locale](../decisions/ADR-004-local-persistence-drift-shared-prefs.md) et la [reconstruction native de Stitch](../decisions/ADR-008-custom-flutter-theme-from-stitch.md). Valider l’outillage du poste avec le [guide Windows](windows-setup.md) et conserver la première résolution `pubspec.lock` du projet applicatif.

## Préparer le jeu de démonstration

Ouvrir une session PowerShell depuis la racine du dépôt pour isoler la configuration de démonstration.

~~~powershell
$noemaDemo = Join-Path ([System.IO.Path]::GetTempPath()) ("noema-demo-" + [guid]::NewGuid())
uv sync --project tools/publisher --locked
uv run --project tools/publisher noema-demo --output $noemaDemo
$env:LOCAL_CATALOG_PATH = Join-Path $noemaDemo 'catalog.json'
$env:LOCAL_MEDIA_ROOT = Join-Path $noemaDemo 'media'
$env:NOEMA_ENV = 'local'
$env:BACKEND_HOST = '127.0.0.1'
$env:BACKEND_PORT = '8000'
$env:PUBLIC_MEDIA_BASE_URL = 'http://127.0.0.1:8000/media'
uv sync --project backend --locked
uv run --project backend python -m app
~~~

Utiliser l’adresse du client dès le lancement de l’API. Le backend incorpore `PUBLIC_MEDIA_BASE_URL` dans les représentations JSON.

| Client de développement | `NOEMA_API_BASE_URL` à transmettre au futur client | Valeur `PUBLIC_MEDIA_BASE_URL` du serveur |
| --- | --- | --- |
| Outils sur le poste hôte | `http://127.0.0.1:8000/v1` | `http://127.0.0.1:8000/media` |
| Émulateur Android | `http://10.0.2.2:8000/v1` | `http://10.0.2.2:8000/media` |
| Android USB avec `adb reverse tcp:8000 tcp:8000` | `http://127.0.0.1:8000/v1` | `http://127.0.0.1:8000/media` |

`NOEMA_API_BASE_URL` inclut déjà `/v1`. Conserver ce préfixe lors de la résolution des routes clientes. Les URL des médias sont absolues et doivent être utilisées telles que reçues. Pour des essais HTTP locaux, limiter toute exception cleartext au profil de développement. Les builds de distribution requièrent HTTPS. La recette sur émulateur et sur téléphone reste à effectuer avec une application installée. [Exploitation locale et réseau](local-environment.md).

## Contrat à intégrer en phase 04

L’[OpenAPI versionné](../../backend/openapi.json) est le contrat machine. Le [contrat REST](../architecture/api-design.md) et les [formats d’erreur](../architecture/error-handling.md) expliquent son usage.

| Écran | Appel et règles |
| --- | --- |
| Sanctuaire | `GET /v1/sanctuary`. `featured_episode` et `quote` peuvent être nuls. `recent_episodes` contient jusqu’à cinq autres épisodes. |
| Catalogue | `GET /v1/episodes?theme=<slug>&limit=20&offset=0`. `total` compte les résultats après filtre. Incrémenter `offset` du nombre reçu et arrêter à `total`. Réinitialiser l’offset au changement de thème. Le tri est par date décroissante puis slug croissant. |
| Thèmes | `GET /v1/themes`. Les filtres utilisent `slug`, les compteurs utilisent `episode_count`. |
| Recherche | `GET /v1/search?q=<requête>&limit=20`. La recherche ignore casse et accents sur titre, résumé, intervenant et notions. `related_concepts` contient au plus vingt notions. Le compteur d’écran reflète la taille de la liste reçue. Une requête vide reste côté client. |
| Détails | `GET /v1/episodes/{slug}`. La projection est enveloppée dans `episode`. `duration_seconds` est exprimée en secondes entières et `published_at` est en UTC. |

Corréler les échecs au moyen de `X-Request-ID`. Distinguer un `404` de fiche, un `422` de saisie et un `429` avec `Retry-After`. Utiliser le catalogue déjà en cache pour le parcours hors ligne lorsque disponible et prévoir un état de réessai pour les erreurs réseau et les `5xx`.

Une réponse `304` à `If-None-Match` a un corps vide. Réutiliser la représentation déjà enregistrée pour exactement la même URL et les mêmes paramètres. Associer le texte alternatif de la couverture à `cover_alt` et conserver un visuel local de repli. [Référence cache et projections](../architecture/api-design.md).

## Références de conception et contrôles

- Construire des widgets Material 3 natifs et utiliser les [jetons](../design/design-tokens.md), les [composants](../design/component-inventory.md) et les [correspondances Flutter](../design/flutter-design-mapping.md).
- Prendre les [spécifications d’écran](../design/screen-specifications.md), les [routes](../design/navigation-flows.md) et l’[inventaire](../design/screen-inventory.md) comme références après l’audit Stitch. Le thème clair doit être validé indépendamment sur les écrans qui n’ont qu’un export sombre.
- Approvisionner les polices Playfair, Poppins et Source Code Pro et conserver leurs notices de licence. Prévoir l’emblème natif et la couverture de repli. Les couvertures pédagogiques proviennent de `noema-demo` et les URL temporaires Stitch sont réservées à la référence visuelle. [Inventaire des ressources](../design/asset-inventory.md).
- Appliquer les [règles d’accessibilité](../design/accessibility.md) aux composants : cibles tactiles Noema de 48×48 dp, contraste calculé, commandes `Semantics`, taille de texte 2× et mouvement réduit. Les tests de régression visuelle doivent couvrir les deux thèmes. [Stratégie de validation visuelle](../design/visual-validation.md).

## Lecture audio prévue

Utiliser une seule instance du lecteur et déléguer session, interruption et contrôles natifs au trio `just_audio`, `audio_service` et `audio_session`. Le contrat local fournit des AAC-LC M4A `audio/mp4` avec démarrage rapide et requêtes partielles. Lire `audio_url` et traiter les erreurs de média séparément des erreurs de catalogue. Tester les commandes natives, le seek, la reprise locale et la lecture en arrière-plan sur appareil pendant les phases prévues. [Contrat streaming et machine à états](../architecture/audio-streaming.md).
