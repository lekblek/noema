# Suivi de progression (Progress)

*Dernière mise à jour le 2026-12-03 après validation de la phase 03.*

## Synthèse par phase

| Phase | Statut | Progression | Commentaire |
| :--- | :--- | :--- | :--- |
| **Phase 00 — Initialisation & Architecture** | Terminée | 100 % | Livrables relus lors de la reprise Codex et versions du poste Windows contrôlées |
| **Phase 01 — Backend FastAPI Local** | Terminée | 100 % | P01-T01 à P01-T06 vérifiées sur Windows |
| **Phase 02 — Outil CLI Publication Privée** | Terminée | 100 % | P02-T01 à P02-T05 vérifiées sur Windows |
| **Phase 02.5 — Audit et consolidation** | Terminée | 100 % | P025-T01 à P025-T05 validées. [Verdict et conditions Flutter](../audits/phase-02.5/final-report.md) |
| **Phase 03 — Socle Flutter & Design System** | Terminée | 100 % | P03-T01 à P03-T04 validées. [Rapport de phase 03](../audits/phase-03/final-report.md) |
| **Phase 04 — Écrans Éditoriaux & Cache** | À faire | 0 % | Dépend de Phases 01 & 03 |
| **Phase 05 — Lecteur Audio & Reprise Locale** | À faire | 0 % | Dépend de Phase 04 |
| **Phase 06 — Qualité, Accessibilité & Tests E2E** | À faire | 0 % | Dépend de Phase 05 |
| **Phase 07 — Infra Cloud, Docker & CI/CD** | À faire | 0 % | Dépend de Phase 06 + autorisation cloud explicite |
| **Phase 08 — Release Android & iOS** | À faire | 0 % | Dépend de Phase 07 |

## Preuves de validation

L’audit de reprise a confirmé la présence des dix ADR, des treize écrans et
du système de design Stitch. Les liens relatifs de la documentation ont
été contrôlés. L’architecture locale, les frontières cloud et les décisions
de confidentialité des ADR ont été conservées. Les enveloppes et les bornes
laissées ouvertes par le contrat initial figurent dans
[le contrat REST](../architecture/api-design.md). Les quatre skills Noema
sont utilisables depuis la même arborescence par Codex et Antigravity.

| Tâche | Preuve |
|---|---|
| P01-T01 | `uv sync`, `uv lock --check` et les commandes de version Ruff, Pyright et Pytest ont réussi sur Windows. Python 3.14.10 est la version locale de référence. La suite passe aussi sur Python 3.12.12. |
| P01-T02 | Tests Pydantic Settings, CORS, quota local, corrélation et erreurs `422`/`500`. Les sondes ont répondu sur Uvicorn. |
| P01-T03 | Tests de validation des modèles, dates UTC, contraintes média, références et états éditoriaux. |
| P01-T04 | Tests lecture/écriture JSON, catalogue absent ou corrompu, concurrence et conservation de l’instantané après échec de remplacement. |
| P01-T05 | Requêtes HTTP réelles `200`, `206`, `400`, `404`, `416`. La plage `0-1023` a renvoyé `Content-Range: bytes 0-1023/7268`, `Content-Length: 1024` et `Accept-Ranges: bytes`. Les tests couvrent également les jonctions Windows et les médias archivés. |
| P01-T06 | Routes catalogue et recherche vérifiées sur Uvicorn, cache conditionnel `304`, mauvaise requête `422` et catalogue corrompu `503`. Swagger et ses ressources locales répondent `200`. Pytest contrôle la correspondance avec `backend/openapi.json`. |

`uv run ruff check .`, `uv run ruff format --check .`, `uv run pyright`
et `uv run pytest` ont réussi. Sur chacune des deux versions de Python,
93 tests ont réussi, zéro a échoué et zéro a été ignoré. `uv audit --locked`
n’a signalé aucune vulnérabilité connue sur les dépendances Python résolues.

La recette HTTP a validé les URL annoncées pour l’émulateur et la redirection
USB avec un serveur lié à `127.0.0.1`. La connexion depuis un appareil
physique et la lecture Flutter restent à vérifier lors de l’intégration
mobile. La protection réseau distribuée et les adaptateurs cloud relèvent
de la phase 07.

## Preuves de validation de la phase 02

| Tâche | Preuve |
|---|---|
| P02-T01 | `uv sync`, `uv lock --check` et `uv run noema-publish --help` vérifiés. FFmpeg et FFprobe 8.1 observés sur Windows. |
| P02-T02 | Tests YAML et JSON, unicité, dates UTC, fichiers absents, ambigus ou corrompus, limites, extension réelle et jonctions Windows. |
| P02-T03 | Traitement FFmpeg réel, AAC-LC 44,1 kHz avec démarrage rapide, mesures post-encodage, WebP 800 × 800 sans EXIF. Les cinq pistes synthétiques durent 12 s et mesurent entre −16,06 et −15,97 LUFS. Un essai stéréo à 48 kHz en entrée a produit un AAC-LC stéréo à 44,1 kHz, à −16,05 LUFS. |
| P02-T04 | Deux processus CLI ont publié des épisodes distincts sans perte et rejeté un doublon. Tests de rollback et reprise de journaux avant ou après commit. `validate` et `--dry-run` laissent le catalogue et le stockage intacts. La synchronisation des thèmes est idempotente. |
| P02-T05 | `noema-demo` a publié quatre thèmes, une citation et cinq épisodes dans un répertoire isolé. Uvicorn a découvert le catalogue peuplé avec le même processus. |

`ruff check`, `ruff format --check` et Pyright ont réussi sur les deux
projets. Le publisher a **58 tests réussis, zéro échec et zéro test ignoré**
sur Windows avec Python 3.12.12 et 3.14.10. Le backend a **93 tests réussis,
zéro échec et zéro test ignoré** sur Python 3.14.10. L’audit n’a signalé
aucune vulnérabilité connue après mise à jour vers Pillow 13.0.0 et
FileLock 4.3.2.

La recette Uvicorn a renvoyé `200` sur `/health/ready`, `/v1/sanctuary`,
`/v1/episodes`, la fiche publiée, `/v1/themes`, `/v1/search` et la
couverture. L’audio a répondu `206` avec `Content-Range: bytes 0-1023/194566`,
`Content-Length: 1024` et `Accept-Ranges: bytes`. Le même serveur a renvoyé
`404` pour un épisode simulé puis `200` après sa publication effective.
[Guide éditeur](../../tools/publisher/README.md) ·
[Garanties et limites de récupération](../architecture/audio-publication.md).

## Preuves de validation de la phase 02.5

Les cinq tâches de consolidation ont été vérifiées. Les suites finales
ont 107 tests backend et 70 tests publisher réussis par environnement
sur Windows Python 3.12, 3.13 et 3.14, et Ubuntu 24.04 sous WSL avec
Python 3.12. Le contrat OpenAPI a été régénéré et comparé, une recette
Uvicorn a vérifié la publication, le cache et le streaming, et une copie du
catalogue de démonstration a été restaurée. Les mesures établissent
le coût du catalogue JSON à trois tailles et les seuils à surveiller.

[Preuves détaillées](../audits/phase-02.5/validation-evidence.md) ·
[Benchmark](../audits/phase-02.5/performance-review.md) ·
[Passation Flutter](../development/phase-03-handoff.md).

## Preuves de validation de la phase 03

Les quatre tâches du socle Flutter ont été vérifiées. La suite compte
115 tests réussis, dont 26 golden, et un scénario d’intégration sur Android.
L’application et la galerie ont démarré sur un profil Pixel 7 Pro, avec
recette des thèmes, du texte jusqu’à 2× et des ressources hors connexion.
La preuve iOS requiert un poste macOS et la recette de distribution.

[Preuves détaillées](../audits/phase-03/validation-evidence.md) ·
[Captures Android](../audits/phase-03/visual-review.md#captures-android) ·
[Passation phase 04](../development/phase-04-handoff.md).
