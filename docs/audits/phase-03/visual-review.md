# Revue visuelle — Phase 03

Les [26 références](../../../mobile/test/core/widgets/goldens/) ont été ouvertes et inspectées sur fond Obsidienne ou Ivoire. Elles fixent le rendu Flutter des composants isolés, avec les polices et la couverture du dépôt. Les tailles contractuelles visées par la recette Android sont 390 × 844 et 412 × 915 dp.

| Composant | Référence dans les exports Stitch | Observation du rendu |
| --- | --- | --- |
| `NoemaEmblemPainter` | `noema_splash`, `noema_propos` | Disque sauge, anneau, tracé discontinu et axe vertical dessinés en Dart. |
| `NoemaAppBar` | Sanctuaire clair/sombre, Catalogue, Thèmes | Marque et signature alignées sur les actions. Titre contextuel et retour en variante. |
| `NoemaPrimaryButton` | Sanctuaire, erreur réseau et fiche d’épisode | Pilule pleine, icône facultative, texte adaptatif. |
| `NoemaSecondaryButton` | Sanctuaire, état vide et erreur réseau | Contour visible et libellé contrasté dans les deux thèmes. |
| `NoemaIconButton` | Catalogue, recherche et en-têtes | Symbole Material et cible de 48 dp. |
| `EpisodeListCard` | Catalogue et résultats de recherche | Pochette locale, thème et durée monospace, titre et résumé. Métadonnées claires en `secondary` ou `onSurfaceVariant`. |
| `FeaturedEpisodeCard` | Sanctuaire clair/sombre | Grande couverture et pile éditoriale. Les actions passent sur une nouvelle ligne au besoin. |
| `ThemeCategoryCard` | Thèmes & sujets | Carte tonale, compteur, titre Playfair et flèche. |
| `EditorialQuoteBlock` | Sanctuaire clair/sombre | Citation Playfair italique, filets tonaux et attribution. |
| `NoemaSearchBar` | Catalogue, résultats, état vide | Champ en pilule, loupe et effacement. |
| `NoemaSkeletonCard` | État de chargement | Miniature et barres tonales. Opacité fixe lorsque le mouvement est réduit. |
| `NoemaEmptyState` | État vide | Message et action, avec symbole de recherche vide. |
| `NoemaErrorState` | Erreur réseau | Symbole, message de cause, reprise et variante hors ligne. |

Les ajustements du [rapport Stitch](../../design/stitch-export-audit.md) sont appliqués dans le périmètre des composants. La revue des écrans lecteur, paramètres, à propos et des parcours éditoriaux complets est liée à leur implémentation.

## Captures Android

| Capture | Contrôle |
| --- | --- |
| [Ouverture, 390 × 844 dp](screenshots/android-splash-390x844.png) | Démarrage de l’APK standard et identité sur la surface Obsidienne. |
| [Galerie Obsidienne, 390 × 844 dp](screenshots/android-gallery-obsidienne-390x844.png) | Thème par défaut, texte 1×, en-tête et zone sûre. |
| [Galerie Ivoire, 412 × 915 dp](screenshots/android-gallery-ivoire-412x915.png) | Thème clair, métadonnées et commandes système lisibles. |
| [Ivoire, texte 1,5×](screenshots/android-gallery-ivoire-412x915-150.png) | Agrandissement intermédiaire et champs. |
| [Ivoire, texte 2×](screenshots/android-gallery-ivoire-412x915-200.png) | Texte long, choix actif et mouvement réduit. |
| [Ivoire hors connexion à 2×](screenshots/android-gallery-hors-ligne-412x915-200.png) | Couverture locale et titre d’épisode long. |
| [Démarrage de la galerie hors connexion](screenshots/android-gallery-demarrage-hors-ligne-412x915.png) | Couverture et polices affichées après arrêt puis relance du processus. |
| [Vide et erreur à 2×](screenshots/android-gallery-etats-412x915-200.png) | Libellés, actions et filets lisibles au scroll. |
| [Focus TalkBack](screenshots/android-gallery-talkback-412x915.png) | Focus Android visible lors de la première passe TalkBack, avant l’ajustement de l’en-tête. L’activation du service a aussi été confirmée après l’ajustement. |

Les tailles sont exprimées en dp. Les fichiers d’origine sont capturés à une densité de pixels de 2. Les grands contenus restent défilables dans la zone sûre.
