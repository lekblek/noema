# Revue documentaire

La documentation est organisée par lecteur dans
[l’index Noema](../../README.md). La documentation des interfaces est tenue
près des implémentations. Le contrat OpenAPI est généré, vérifié par les
tests et complété par le guide des consommateurs.

| Corpus | Contrôle | Consolidation |
|---|---|---|
| Vision, personas, parcours et limites | Lecture du référentiel produit et recoupement avec les routes et le CLI | Harmoniser le tri, les champs de recherche, l’adresse des sondes et la création éditoriale. |
| Architecture et ADR | Dix ADR examinés. Séparation entre composants locaux et cible cloud | Représenter les flux réellement exécutés, le cycle des statuts et le point de publication effectif. |
| Stitch et design | 13 exports, 5 URL AIDA distinctes et 5 références de templates manquants. Aucun fichier de production Flutter à ce stade | Conserver les références immuables, distinguer les droits attestés et préparer les substitutions de ressources. |
| Contrastes | Sur ivoire, `#737873` atteint 4,27:1. Sur `#F4F4F0`, il atteint 4,08:1. `#434844` atteint respectivement 8,86:1 et 8,47:1 | Fixer le jeton de texte secondaire et distinguer le seuil WCAG du minimum Noema de 48 dp. |
| Développement et exploitation | Comparer les commandes au code et vérifier les chemins et ancres | Références variables, sauvegarde/restauration locale, vérification du contrat et passation Flutter. |

Les URL temporaires des maquettes n’attestent pas les droits de réutilisation.
La phase 03 doit choisir des actifs locaux et enregistrer la provenance et
les licences. L’inspection statique des exports prépare la comparaison des
rendus natifs. Les tests Flutter, talkback et VoiceOver restent associés
aux jalons mobiles.

[Audit Stitch](../../design/stitch-export-audit.md) ·
[Accessibilité WCAG 2.2](https://www.w3.org/TR/WCAG22/) ·
[Passation Flutter](../../development/phase-03-handoff.md).
