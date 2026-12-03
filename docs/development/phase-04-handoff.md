# Passation — Phase 04

Le socle est dans [mobile/](../../mobile/README.md). La [matrice de validation phase 03](../audits/phase-03/final-report.md) donne les preuves et les limites de la recette.

## Points d’intégration

1. Reprendre [ADR-002](../decisions/ADR-002-flutter-feature-first-riverpod-gorouter.md), [ADR-004](../decisions/ADR-004-local-persistence-drift-shared-prefs.md), le [contrat OpenAPI](../../backend/openapi.json) et la [passation API de phase 02.5](phase-03-handoff.md).
2. Ajouter les DTO, le client Dio, la navigation et le cache selon [P04-T01 et suivantes](../roadmap/steps.md#phase-04--écrans-éditoriaux-navigation-réseau--cache). Gérer les entêtes de revalidation conformément aux preuves API. Sélectionner l’URL locale à l’exécution selon l’environnement.
3. Réutiliser `NoemaTheme` et les composants de `lib/core/widgets/`. Brancher les images autorisées par l’intermédiaire des cartes et garder la couverture locale lors d’un défaut d’image. Examiner et documenter la provenance des couvertures éditoriales.
4. Valider chaque écran réel aux deux tailles Android de référence, pour les deux thèmes et avec texte agrandi. En phase 05, valider la lecture, le cycle de vie et les interruptions audio. En phase 06, finir la recette accessible E2E et sur appareil. Compiler et valider iOS sur macOS avec Xcode.

L’équipe mobile porte la validation des écrans et des contrats en phase 04, puis la lecture native en phase 05. La recette qualité clôt les vérifications sur appareils et les parcours E2E en phase 06. La validation et la signature iOS sont rattachées à la préparation de distribution sur macOS.

Les composants de navigation, puces de filtrage du catalogue, mini-lecteur et bandeau de lecture restent associés à leurs phases respectives dans l’[inventaire des composants](../design/component-inventory.md).
