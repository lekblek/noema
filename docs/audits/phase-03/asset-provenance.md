# Provenance des ressources mobiles

Les cinq polices sont des distributions officielles Google Fonts copiées sans conversion. Les chemins du tableau sont relatifs à `mobile/assets/fonts/`. Les notices SIL Open Font License 1.1, conservées à l’identique, font partie du bundle et sont enregistrées pour l’écran de licences du SDK.

| Source épinglée | Fichier local | Graisses et usage | SHA-256 |
| --- | --- | --- | --- |
| [Google Fonts / Playfair](https://github.com/google/fonts/tree/8b0a1d0f5983c89bc2b93f1b5fb55f9e252744b5/ofl/playfair) | `Playfair.ttf` | Variable droite, 400/500/600, titres et marque | `33cfecbc9948cf9eafe54dc9f36d19a03b393cf12221b20be235926d1ca1db61` |
| Même révision Playfair | `Playfair-Italic.ttf` | Variable italique, citations et signature | `ae0d7a72a93804925040c277b4cd7e0607f48bb68dbbce70e3da6b5949f911ca` |
| Même révision Playfair | `Playfair-OFL.txt` | Notice SIL OFL 1.1 | `7d16bbb17375beefaa4d1d25c41f860cb161c9e614b44af790983a9fd7102627` |
| [Google Fonts / Poppins](https://github.com/google/fonts/tree/fed5da597e27464f90d03bc888ebfd428998aa36/ofl/poppins) | `Poppins-Regular.ttf` | 400, texte courant | `7e65201e9b79159e2300267cc885e16c8dcef2424cdfa09a29bfb0980a94a7ba` |
| Même révision Poppins | `Poppins-Medium.ttf` | 500, actions et libellés | `90373e7d838d32468438fc3e152dca0bdb12edcab99ea639f158790b1ba1fd05` |
| Même révision Poppins | `Poppins-OFL.txt` | Notice SIL OFL 1.1 | `6be04893d770899a015649c7aa3b582f871b272f8747a92b78b17c3e5c8b2573` |
| [Google Fonts / Source Code Pro](https://github.com/google/fonts/tree/bd62bd8b4715f007af6905b0c9fd030f8410b289/ofl/sourcecodepro) | `SourceCodePro.ttf` | Variable droite, 400/500, durées et repères tabulaires | `b400fc584e10aff25d0e775ce181b4fc1c5ea1b5dc37b81aeb2084375b945790` |
| Même révision Source Code Pro | `SourceCodePro-OFL.txt` | Notice SIL OFL 1.1 | `cb30d3086a8b3ce0b9e3690bf48d6620402b61160bc658076f95180ccd9e9dae` |

## Iconographie et identité

| Référence | Rendu natif et utilisation |
| --- | --- |
| `arrow_back`, `arrow_forward` | `Symbols.arrow_back` dans l’en-tête et `Symbols.arrow_forward` pour les cartes de thème |
| `search`, `close`, `tune` | `Symbols.search` et `Symbols.close` dans la recherche. `Symbols.tune` dans la fixture de l’en-tête |
| `play_arrow`, `play_disabled` | `Symbols.play_arrow` pour la carte à la une et les démonstrations. `Symbols.play_disabled` pour la variante désactivée de galerie |
| `search_off`, `cloud_off` | `Symbols.search_off` et `Symbols.cloud_off` pour le vide et l’erreur |
| Changement de thème | `Symbols.light_mode` et `Symbols.dark_mode` propres à la galerie |

Les glyphes proviennent de [material_symbols_icons 4.2960.0, Apache-2.0](https://pub.dev/packages/material_symbols_icons/versions/4.2960.0/license). L’emblème vectoriel reprend les cercles, l’axe et les points des exports du projet. [Le générateur local](../../../mobile/tool/generate_identity.py) crée la couverture géométrique, les ressources Android adaptatives et héritées et l’icône iOS. Commande depuis la racine.

```powershell
uv run --project tools/publisher --locked python mobile/tool/generate_identity.py
```

Les cinq références temporaires d’image identifiées par l’audit Stitch sont couvertes par la stratégie de substitution de la [passation](../../development/phase-03-handoff.md). Dans la phase 03, les cartes et la galerie utilisent la couverture locale originale. R025-05 est traité pour ces actifs. La provenance des futures couvertures éditoriales doit être vérifiée à leur intégration en phase 04.
