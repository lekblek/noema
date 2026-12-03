# Revue des dépendances

Les projets gardent deux verrous reproductibles. Aucune mise à jour de
dépendance Python n’est nécessaire pour ces corrections. Les ressources
Swagger changent d’emplacement dans la roue backend avec leurs fichiers de
licence. Les outils de mesure et d’analyse sont utilisés en environnement
éphémère via uv. Ils ne deviennent pas des dépendances du produit.

| Usage | Versions verrouillées examinées | Licences déclarées |
|---|---|---|
| ASGI et HTTP | FastAPI 0.165.1, Starlette 1.10.0, Uvicorn 0.55.0 | MIT, BSD-3-Clause, BSD-3-Clause |
| Domaine et configuration | Pydantic 2.14.4, Pydantic Settings 2.16.4 | MIT |
| Publication | Click 8.5.1, Pillow 13.0.0, PyYAML 6.0.4, FileLock 4.3.2 | BSD-3-Clause, MIT-CMU, MIT, MIT |
| Vérification | Ruff 0.17.6, Pyright 1.1.414, Pytest 9.2.0, HTTPX2 2.17.1 | MIT pour les trois premiers, BSD-3-Clause pour HTTPX2 |
| Swagger | Swagger UI 5.36.0, bundle et notices identiques à la référence | Apache-2.0 et notices de bundle |

Les métadonnées de roues ont été lues avec `importlib.metadata`. Starlette
est déclarée directement car le backend utilise ses réponses et middlewares.
Pydantic et Pydantic Settings sont utilisés explicitement dans le publisher.
La dépendance locale vers le package backend inclut ses dépendances ASGI.
L’isolation du domaine en un troisième package a été écartée dans cette
phase, le CLI s’exécutant indépendamment des routeurs. Les suites backend
et publisher vérifient le partage réel sur le disque.

- `uv sync --locked` et `uv lock --check` vérifient les verrous. L’audit
  `uv audit --locked` couvre les transitives de chaque projet. Les résultats
  figurent dans les [preuves](validation-evidence.md).
- La baseline Windows utilisait le build Gyan 8.1. Un build portable
  BtbN `n8.1.4-20261203`, publié par un distributeur référencé par FFmpeg,
  a été sélectionné dans un dossier temporaire. SHA-256 validé
  `9757878668926e7b7b3a60f7f6d31f60189faa31e97847a8319929a6f09aa068`.
  `FFMPEG_BIN` et `FFPROBE_BIN` ciblent ce même millésime durant la recette.
  [FFmpeg 8.1.4](https://ffmpeg.org/download.html#release_8.1) ·
  [Distributeur BtbN](https://github.com/BtbN/FFmpeg-Builds/releases/tag/latest).
- Le FFmpeg Ubuntu 24.04 de WSL est utilisé pour des sources synthétiques
  uniquement. La version de distribution observée est
  `6.1.1-3ubuntu5`. Ubuntu publie des correctifs de sécurité pour cette
  branche dans des révisions ultérieures. Choisir un build corrigé pour
  traiter un média non fiable. [Avis Ubuntu USN-8915-1](https://ubuntu.com/security/notices/USN-8915-1) ·
  [Avis amont FFmpeg](https://ffmpeg.org/security.html).

Les liens de provenance et licences des polices destinées à Flutter
figurent dans la [passation](../../development/phase-03-handoff.md).
