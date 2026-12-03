# Rapport final — Phase 02.5 Noema

## Synthèse exécutive

La référence `5511409` livrait une chaîne locale déjà opérationnelle et
151 tests Windows réussis. L’audit a corrigé l’installation de Swagger
hors checkout, la sémantique HTTP des médias, le coût des lectures JSON,
les chemins de validation et de reprise du publisher et les procédures
éditoriales. L’API et le CLI restent séparés, avec domaine et stockage
locaux partagés.

Le cache par version de fichier évite de reparcourir le JSON stable.
À 10 000 épisodes, le P95 local de la liste est passé de 266,13 ms à
4,23 ms. Le scénario mixte à quatre clients est passé de 992,69 ms à
136,40 ms. Ces valeurs ne représentent pas des capacités d’hébergement.
[Protocole et mesures](performance-review.md).

## Résultats par priorité

| Priorité | Corrigés | Mitigés ou reportés |
|---|---:|---:|
| P0 | 0 | 0 |
| P1 dans le périmètre local | 4 | 0 |
| P2 | 8 | 2 |
| P3 local | 0 | 1 |

Voir le [registre détaillé](findings.md) pour les causes et les preuves.
Le risque de politiques d’abus et de droits locaux est traité comme
condition avant une mise en service publique. Les actifs Stitch sans
licence attestée restent des références de conception.
[Risques résiduels](risk-register.md).

## Modifications

- Backend. Cache mono-instantané, bornes UTC, médias conditionnels,
  comportement du quota sous montage ASGI, OpenAPI régénéré et
  stockage local testé en écriture défaillante.
- Publisher. Copie privée bornée pour valider les médias, lecture des
  métadonnées sur le fichier vérifié, résultat confirmé après remplacement
  du catalogue et diagnostics d’erreur assainis.
- Packaging. Les six ressources et notices Swagger sont déplacées
  telles quelles de `backend/vendor/swagger-ui/` à
  `backend/app/vendor/swagger-ui/`. Ce déplacement corrige leur
  présence dans la roue. Les dépendances Python de projet sont
  conservées.
- Documentation. Le corpus existant distingue mieux les implémentations
  locales des cibles, formalise le statut éditorial et la sécurité,
  explique la sauvegarde et guide le prochain client. Les nouveaux
  documents regroupent [index](../../README.md),
  [configuration](../../development/configuration.md),
  [vocabulaire](../../product/editorial-rules.md) et
  [passation](../../development/phase-03-handoff.md).

## Preuves et limites

Les [commandes et résultats](validation-evidence.md) regroupent les
contrôles Windows et Linux, la couverture, les audits, l’installation de
la roue et la publication sur Uvicorn. Les suites consolidées comptent
107 tests backend et 70 tests publisher sur chacune des trois versions Python Windows et sur WSL2 avec Python 3.12.3. Les rapports de couverture combinée donnent 95 % pour le backend et 86 % pour le publisher. La recette a validé le média
local à `206`, la revalidation à `304` et la protection à `404`.
Le serveur a découvert les nouvelles publications avec le même processus.

Les [revues](audit-plan.md) couvrent le produit, les dix ADR, les treize
exports Stitch, le domaine, l’API, les médias et la chaîne éditoriale.
La [matrice](traceability.md) distingue la conception mobile et les
preuves serveur. La [revue de scalabilité](scalability-review.md) fixe les
seuils qui déclencheront de nouvelles mesures.

## Évaluation technique

Notes argumentées sur 10. Les notes évaluent le périmètre observé.

| Axe | Avant → après | Justification |
|---|---:|---|
| Architecture | 7 → 8 | Séparation nette et décisions conservées. Modes locaux et cible cloud mieux distingués. |
| Qualité du code | 7 → 8 | Corrections ciblées, contrats testés, chemins de reprise vérifiés. |
| Maintenabilité | 7 → 8 | Références unifiées et choix documentés. Les deux environnements restent distincts. |
| Scalabilité | 5 → 7 | Cache d’une génération, budget mesuré. Recherche sans résultat linéaire et charge hébergée à vérifier. |
| Sécurité | 6 → 7 | Contrôles locaux, dépendances et binaires corrigés en recette. Durcissement d’exploitation à réaliser. |
| Performance | 6 → 8 | Baisse des coûts JSON observée et transfert média borné. Mesure sur un seul poste. |
| Testabilité | 7 → 9 | Couverture de branches, plusieurs Python, Linux, vrai serveur et panne simulée. |
| Fiabilité | 7 → 8 | Reprise et sauvegarde exercées localement. Reprise après panne d’infrastructure à vérifier. |
| Documentation | 6 → 8 | Guides, modèle de données, contrat, C4 et limites alignés et liés. |
| Expérience développeur | 7 → 8 | Démarrage et restauration reproductibles. Ressources Swagger dans la roue. |
| Reproductibilité | 7 → 8 | Deux verrous, données synthétiques, version d’outils relevée. FFmpeg reste un outil externe. |
| Préparation à la phase 03 | 6 → 8 | Contrats, règles et références mobiles transmis. Actifs et validation native à livrer en phase mobile. |

## Verdict

**GO WITH CONDITIONS.** La phase 03 peut commencer sans refonte du backend
ni du publisher. Valider la provenance et les notices des actifs embarqués,
puis tester le design natif sur les plateformes prévues. Sélectionner
des binaires FFmpeg et FFprobe corrigés avant ingestion de médias non
fiables. Conserver le jalon de durcissement et de restauration pour
l’exposition publique en phase 07.

## Inventaire des fichiers

**24 fichiers créés**
~~~text
backend/app/core/http_cache.py
backend/tests/test_local_media_storage.py
docs/README.md
docs/audits/phase-02.5/architecture-review.md
docs/audits/phase-02.5/audit-plan.md
docs/audits/phase-02.5/baseline.md
docs/audits/phase-02.5/benchmark.py
docs/audits/phase-02.5/code-quality-review.md
docs/audits/phase-02.5/dependency-review.md
docs/audits/phase-02.5/documentation-review.md
docs/audits/phase-02.5/final-report.md
docs/audits/phase-02.5/findings.md
docs/audits/phase-02.5/performance-review.md
docs/audits/phase-02.5/remediation-plan.md
docs/audits/phase-02.5/risk-register.md
docs/audits/phase-02.5/scalability-review.md
docs/audits/phase-02.5/security-review.md
docs/audits/phase-02.5/testing-review.md
docs/audits/phase-02.5/traceability.md
docs/audits/phase-02.5/validation-evidence.md
docs/audits/phase-02.5/verify-http.py
docs/development/configuration.md
docs/development/phase-03-handoff.md
docs/product/editorial-rules.md
~~~

**67 fichiers modifiés**
~~~text
AGENTS.md
CHANGELOG.md
CONTRIBUTING.md
DESIGN.md
README.md
backend/app/catalog/domain.py
backend/app/catalog/local_repo.py
backend/app/catalog/router.py
backend/app/core/config.py
backend/app/core/docs.py
backend/app/core/security.py
backend/app/media/router.py
backend/openapi.json
backend/tests/test_api_v1.py
backend/tests/test_errors.py
backend/tests/test_local_repo.py
backend/tests/test_media_range.py
backend/tests/test_schemas.py
docs/architecture/api-design.md
docs/architecture/architecture-overview.md
docs/architecture/audio-publication.md
docs/architecture/backend-architecture.md
docs/architecture/c4-component.md
docs/architecture/c4-container.md
docs/architecture/c4-context.md
docs/architecture/data-model.md
docs/architecture/domain-model.md
docs/architecture/media-storage.md
docs/architecture/observability.md
docs/architecture/scalability.md
docs/architecture/security-architecture.md
docs/deployment/backup-and-recovery.md
docs/deployment/docker.md
docs/deployment/environments.md
docs/design/accessibility.md
docs/design/asset-inventory.md
docs/design/screen-specifications.md
docs/design/stitch-export-audit.md
docs/development/coding-standards.md
docs/development/dependency-management.md
docs/development/prerequisites.md
docs/development/quality-gates.md
docs/development/testing-strategy.md
docs/development/troubleshooting.md
docs/product/functional-requirements.md
docs/product/mvp-scope.md
docs/product/non-functional-requirements.md
docs/product/user-journeys.md
docs/roadmap/backlog.md
docs/roadmap/definition-of-done.md
docs/roadmap/milestones.md
docs/roadmap/progress.md
docs/roadmap/risks.md
docs/roadmap/roadmap.md
docs/roadmap/steps.md
tools/publisher/README.md
tools/publisher/publisher/audio_processor.py
tools/publisher/publisher/cli.py
tools/publisher/publisher/demo.py
tools/publisher/publisher/errors.py
tools/publisher/publisher/image_processor.py
tools/publisher/publisher/paths.py
tools/publisher/publisher/pipeline.py
tools/publisher/publisher/validator.py
tools/publisher/tests/test_media_processing.py
tools/publisher/tests/test_publish_e2e.py
tools/publisher/tests/test_validator.py
~~~

**6 fichiers déplacés**
~~~text
backend/vendor/swagger-ui/LICENSE → backend/app/vendor/swagger-ui/LICENSE
backend/vendor/swagger-ui/NOTICE → backend/app/vendor/swagger-ui/NOTICE
backend/vendor/swagger-ui/README.md → backend/app/vendor/swagger-ui/README.md
backend/vendor/swagger-ui/swagger-ui-bundle.js → backend/app/vendor/swagger-ui/swagger-ui-bundle.js
backend/vendor/swagger-ui/swagger-ui-bundle.js.LICENSE.txt → backend/app/vendor/swagger-ui/swagger-ui-bundle.js.LICENSE.txt
backend/vendor/swagger-ui/swagger-ui.css → backend/app/vendor/swagger-ui/swagger-ui.css
~~~
