# Rapport de clôture — Phase 03

## Synthèse

Le socle Flutter de Noema regroupe le démarrage en français, les thèmes Material 3 Obsidienne et Ivoire, les ressources localisées et les treize composants demandés. Les treize exports Stitch ont servi de référence. La galerie de développement permet de recetter le socle et d’essayer les variantes en isolation.

## État initial et travail réalisé

`main` pointait sur `97d2c1ab1a222d156b62cfc884391adfe0da0dea` et l’arbre de travail était propre. L’exécution a suivi quatre étapes.

1. Contrôle du dépôt, du contrat OpenAPI, des références Stitch et de l’outillage. Initialisation Android et iOS avec l’identifiant provisoire `app.noema.podcast`.
2. Intégration des polices et notices vérifiées, des symboles Material et de l’identité graphique native.
3. Construction des deux thèmes explicites et des composants de présentation. Les cartes reçoivent leurs valeurs, visuels et callbacks sans logique métier.
4. Recette Flutter et Android, revue des références golden et préparation des étapes suivantes.

## Traçabilité

| Tâche | Critère | Preuve exécutée | Résultat | Limitation |
| --- | --- | --- | --- | --- |
| P03-T01 | Socle local, français, dépendances verrouillées et exécutable Android | Résolution Pub, format, analyse, tests, build, inspection APK et démarrage ADB | APK Android démarré | Compilation iOS à réaliser avec Xcode. Identifiant de distribution provisoire. |
| P03-T02 | Polices et licences locales, fallback original et ressources de lancement | SHA-256, inspection des fichiers, FontTools, régénération des PNG et tests golden | Ressources vérifiées | Provenance des futures couvertures à valider en phase 04. |
| P03-T03 | Deux jeux de rôles explicites, typographie et contrastes | Tests des 31 rôles par thème, des styles et des ratios, des jetons de dimension et de mouvement | Validé | Ratios à vérifier sur les compositions d’écran futures. |
| P03-T04 | Treize composants, affichage adaptatif et interaction | Tests de sémantique, cibles de 48 dp, callbacks, 320 dp à 2×, mouvement réduit et 26 golden | Suite Flutter valide | Recette complète sur appareils et avec lecteurs d’écran en phase 06. |

Voir les [preuves détaillées](validation-evidence.md) pour les versions, contrôles de sécurité, sorties de tests, couverture et APK. Les [sources des ressources](asset-provenance.md) détaillent les licences et les empreintes. La [revue visuelle](visual-review.md) relie chaque composant aux références Stitch et aux captures.

## Fichiers et architecture

- Créés dans `mobile/` : configuration Flutter et verrou Pub, projets natifs, polices et licences, images d’identité, entrée principale, galerie, thème, widgets, tests et références visuelles, générateur d’images.
- Mis à jour : README racine et mobile, CHANGELOG, index de documentation, feuilles de route et risques, inventaire des ressources, stratégie de validation visuelle, stratégie de test et portes de qualité.
- Créés dans `docs/` : ce rapport, les preuves, la revue visuelle, la provenance et la [passation de phase 04](../../development/phase-04-handoff.md).
- Suppressions : aucune.

Le code de thème et les widgets vivent dans `lib/core/`. Les fonctionnalités sont organisées dans `lib/features/`, avec l’ouverture dans `splash/`. La galerie vit dans `lib/dev/` et part de `lib/dev_gallery.dart`. Les dépendances prévues pour la phase 04 sont verrouillées. La navigation éditoriale, la couche réseau, le cache persistant et la lecture audio relèvent de leurs jalons.

## Défauts corrigés et risques

Le thème Ivoire utilise des couleurs dédiées pour les métadonnées, les contrôles respectent le seuil Noema de 48 dp et le skeleton reste fixe lorsque le mouvement est réduit. Le fond des fixtures golden a été corrigé après la première revue afin de capturer les contrastes réels. La vérification native a aussi conduit à conserver le libellé accessible de la recherche après la saisie et à limiter l’espace réservé aux actions d’en-tête pour garder plus de place au titre agrandi. R025-05 est traité pour les ressources embarquées. R025-06 reste suivi pour l’intégration du backend et des parcours en phase 04, la lecture native en phase 05 et la recette E2E sur appareils en phase 06. La validation native iOS reste liée à un hôte macOS.

## Verdict

**GO pour la phase 04.** Les quatre tâches du socle, les contrôles Flutter et la recette Android répondent aux critères de sortie. Les preuves sur appareils physiques, l’intégration audio et la validation iOS restent rattachées aux jalons de la [passation](../../development/phase-04-handoff.md).

## Commandes Git proposées

```powershell
git status --short
git diff --check
git add -- README.md CHANGELOG.md mobile docs/README.md docs/audits/phase-03 docs/development/phase-04-handoff.md docs/development/quality-gates.md docs/development/testing-strategy.md docs/design/asset-inventory.md docs/design/visual-validation.md docs/roadmap/progress.md docs/roadmap/risks.md docs/roadmap/steps.md
git diff --cached --stat
git commit -m "feat(mobile): implementer le socle Flutter et le design system Noema"
```
