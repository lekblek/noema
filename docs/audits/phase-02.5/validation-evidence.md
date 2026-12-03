# Preuves de validation

## Vérifications des projets

Exécuter ces commandes depuis chaque projet, `backend/` et
`tools/publisher/`, après activation du répertoire de données temporaire
pour toute recette qui écrit.

~~~powershell
uv sync --locked
uv lock --check
uv run --locked ruff check .
uv run --locked ruff format --check .
uv run --locked pyright
uv run --locked pytest
uv audit --locked
~~~

Ruff et Pyright réussissent sur les deux projets. Les audits Python
n’identifient aucun avis connu ni statut de projet défavorable dans les
29 paquets backend et 34 paquets publisher examinés. Les versions natives
sont suivies séparément. [Revue des dépendances](dependency-review.md).

| Environnement | Backend | Publisher |
|---|---:|---:|
| Windows Python 3.12.12 | 107 réussis | 70 réussis |
| Windows Python 3.13.17 | 107 réussis | 70 réussis |
| Windows Python 3.14.10 | 107 réussis | 70 réussis |
| Ubuntu 24.04 sous WSL2, Python 3.12.3 | 107 réussis | 70 réussis |

Zéro échec et zéro test ignoré dans les exécutions finales. Chaque version
Windows alternative a utilisé un `UV_PROJECT_ENVIRONMENT` temporaire et
`uv sync --locked --python 3.12` ou `3.13`, puis
`uv run --locked --python <version> pytest -q`.
Sous WSL, chaque projet a utilisé un environnement natif temporaire et
`uv sync --locked --python /usr/bin/python3`, puis
`uv run --locked --python /usr/bin/python3 pytest -q`.
La validation WSL exerce les suites Python et le stockage local.
Le build conteneur et les appareils mobiles relèvent de leurs phases.

## Couverture de branches

Depuis `backend/`, conserver un fichier de mesure temporaire, puis générer
le rapport de lignes et branches. Les tests backend couvrent 95 %, dont
94 % pour le dépôt JSON, 87 % pour le stockage média local et 100 % pour
les routeurs catalogue et média. L’entrée `python -m app` est vérifiée
dans un processus Uvicorn séparé.

~~~powershell
$env:COVERAGE_FILE = Join-Path ([IO.Path]::GetTempPath()) ('noema-cov-' + [guid]::NewGuid())
uv run --locked --with coverage==7.18.0 coverage run --branch --source=app -m pytest
uv run --locked --with coverage==7.18.0 coverage report
~~~

Depuis `tools/publisher/`, utiliser `source=publisher` et
`patch=subprocess` dans le fichier temporaire de configuration coverage
pour prendre en compte les processus CLI. La couverture atteint 86 %, dont 92 % pour le pipeline et la validation, 93 % pour les couvertures et 82 % pour l’audio. Le générateur de démo est aussi exercé par la recette indépendante. Voir la
[configuration Coverage.py](https://coverage.readthedocs.io/en/latest/config.html#run-patch).

## Contrat et recette locales

~~~powershell
uv run --project backend --locked python -m app.export_openapi
uv run --project tools/publisher --locked noema-publish --help
uv run --project tools/publisher --locked python docs/audits/phase-02.5/verify-http.py
~~~

- Régénération du contrat à octets identiques, SHA-256 `f922cc8152c8cb3961203f2cadb3ddeedf3ca30f0373c172f9f9b2463995e875`. Le test API compare également le document servi.
- Roue backend construite et extraite indépendamment du checkout. Swagger, son JavaScript, son CSS et le schéma HTTP ont répondu `200`. Roues backend et publisher installées dans un venv isolé. `noema-publish seed-themes` y a enregistré quatre thèmes et une citation avec chemins explicites. Le script de démonstration requiert ses sources éditoriales.
- Uvicorn, même processus depuis un catalogue vide jusqu’à cinq épisodes synthétiques. Les sondes et toutes les routes catalogue répondent `200`. Le catalogue et l’audio retournent `304` pour une revalidation. `HEAD` avec Range répond `200`.
- Audio `206` pour `bytes=0-1023`, corps de 1 024 octets et `Content-Range: bytes 0-1023/194566`. Couverture WebP 800×800 `200`. La disponibilité reste `200` après fermeture anticipée du client. Un fichier média non référencé reste à `404`.
- Un dossier validé et simulé reste invisible. Après `publish`, la réponse de sa fiche passe de `404` à `200`, sans redémarrage. AAC-LC 12 secondes, 127,5 kbit/s, −16,05 LUFS et −12,03 dBTP pour la piste vérifiée.
- Exercice séparé de sauvegarde/restauration synthétique. Cinq épisodes validés sur la copie, sonde `200`, audio `206` de 1 024 octets et couverture `200`. [Procédure](../../deployment/backup-and-recovery.md).
- Le benchmark s’exécute avec des données synthétiques sur boucle locale. [Commandes, hypothèses et résultats](performance-review.md).

## Sécurité et limites

`uvx bandit -q -r backend/app tools/publisher/publisher -f json`
signale deux alertes faibles B404 et B603, aucune moyenne ou haute.
Les alertes portent sur l’import et l’appel de `subprocess` pour FFmpeg
et FFprobe. Le point d’appel a été revu avec exécutable déterminé,
arguments séparés, `shell=False`, délai borné et options d’entrée locales.
Le code de sortie de Bandit reflète la présence de ces deux constats.

Gitleaks a examiné le texte nouveau ou modifié et n’a détecté aucun secret. Les 207 liens et ancres internes contrôlés sur 112 documents Markdown sont résolus. Le diff
de Stitch est contrôlé et les fichiers Swagger déplacés sont comparés
à leurs blobs de référence. La recette utilise des supports synthétiques
ou le catalogue restauré issu de ces supports. Elle ne couvre pas
l’audio en arrière-plan sur téléphone, les licences d’un média tiers
ni la capacité d’un déploiement cloud.
