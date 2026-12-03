# Documentation Noema

Le backend, le publisher et le socle Flutter fonctionnent en local. Les écrans éditoriaux et le déploiement cloud figurent dans les phases suivantes.

| Besoin | Points d’entrée |
| --- | --- |
| Démarrer sous Windows | [Prérequis](development/prerequisites.md), [installation Windows](development/windows-setup.md), [environnement local](development/local-environment.md), [configuration](development/configuration.md) |
| Publier un épisode | [Guide éditorial](../tools/publisher/README.md), [modèle YAML](../content/templates/episode.yaml), [démonstration](../data/seed/README.md), [pipeline et reprise](architecture/audio-publication.md) |
| Intégrer l’API | [Règles REST](architecture/api-design.md), [OpenAPI canonique](../backend/openapi.json), [erreurs](architecture/error-handling.md), [médias et cache](architecture/media-storage.md) |
| Comprendre le produit | [Vision](product/vision.md), [périmètre MVP](product/mvp-scope.md), [parcours](product/user-journeys.md), [exigences](product/functional-requirements.md), [acceptation](product/acceptance-criteria.md), [règles métier et vocabulaire](product/editorial-rules.md) |
| Reprendre Flutter | [Lancement mobile et galerie](../mobile/README.md), [passation phase 04](development/phase-04-handoff.md), [architecture mobile](architecture/mobile-architecture.md), [jetons](design/design-tokens.md), [écrans](design/screen-inventory.md), [accessibilité](design/accessibility.md) |
| Comprendre les frontières du système | [Vue d’ensemble](architecture/architecture-overview.md), C4 [contexte](architecture/c4-context.md), [conteneurs](architecture/c4-container.md), [composants](architecture/c4-component.md), [ADR](decisions/README.md) |
| Maintenir le projet | [Contribution](../CONTRIBUTING.md), [workflow Git](development/git-workflow.md), [dépendances](development/dependency-management.md), [tests](development/testing-strategy.md), [portes qualité](development/quality-gates.md), [dépannage](development/troubleshooting.md) |
| Sécurité, reprise et cible cloud | [Politique de sécurité](../SECURITY.md), [contrôles actuels](architecture/security-architecture.md), [sauvegarde locale](deployment/backup-and-recovery.md), [services cloud cibles](deployment/google-cloud.md) |
| Vérifier les jalons | [Tâches par phase](roadmap/steps.md), [progression](roadmap/progress.md), [audit 02.5](audits/phase-02.5/final-report.md), [recette du socle Flutter](audits/phase-03/final-report.md) |

## Repères techniques

- **ADR / C4** — historique des décisions et vues de contexte, conteneurs et composants.
- **OpenAPI** — contrat machine des opérations et réponses HTTP versionnées.
- **ETag / 304** — identifiant de représentation et réponse de revalidation sans corps.
- **Verrou / journal** — exclusion des écritures concurrentes et trace de reprise d’une publication.
- **Roue Python** — distribution installable testée indépendamment du checkout. Le jeu de démonstration éditorial est livré avec le dépôt.
- **P95** — valeur sous laquelle se trouvent au moins 95 % des observations de l’échantillon, selon le rang utilisé par le benchmark.
