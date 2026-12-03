---
name: "Noema — Sanctuaire Éditorial"
description: "Système de design minimaliste et contemplatif pour l'application mobile de podcasts philosophiques Noema (« Écouter. Penser. Questionner. »), conçu pour une implémentation Flutter/Dart en thèmes clair et sombre."
---

## Overview

**Noema** est un sanctuaire intellectuel dédié à la philosophie, aux réflexions existentielles, à la conscience, à la psychologie et à la nature humaine. L'interface s'éloigne radicalement des plateformes de streaming musical saturées : aucune surcharge visuelle, aucun dégradé tapageur, aucune gamification ni fonctionnalité sociale.

- **Personnalité de marque :** Contemplative, érudite, sobre et apaisante. Chaque écran privilégie le silence visuel, l'espace négatif généreux et la clarté typographique d'une revue littéraire contemporaine.
- **Public cible :** Auditeurs exigeants, chercheurs de sens et esprits curieux utilisant l'application d'une seule main lors de moments de calme ou de marche.
- **Style visuel :** Éditorial contemporain minimaliste, construit sur des couches tonales (obsidienne profonde, vert sauge sourd, sable chaud et ivoire), sans ombres portées lourdes ni bordures décoratives superflues.
- **Cible technique (Flutter & Dart) :** Tous les jetons sont pensés pour une correspondance directe vers `ThemeData`, `ColorScheme` (Material 3), `TextTheme` et `EdgeInsets` dans Flutter, sans dépendance à des comportements spécifiques au navigateur (pas de survol obligatoire, pas de `backdrop-blur`, cibles tactiles >= 48px).

## Colors

La palette repose sur un contraste organique entre l'**obsidienne** (`#121412`), le **vert sauge profond** (`#2E4035`), le **sable chaud** (`#DCC3A0` / `#6E5B3F`) et l'**ivoire** (`#FAF9F5` / `#E2E3DF`).

- **Thème sombre (par défaut pour l'écoute nocturne et contemplative) :** Fond obsidienne `#121412` (jamais `#000000` pur afin d'éviter le halo lumineux du texte ivoire), surfaces tonales `#1A1C1A` à `#292A28`, sauge brumeux `#B7CCBD` pour les actions principales et sable chaud `#DCC3A0` pour les accents éditoriaux.
- **Thème clair (mode lecture diurne) :** Papier ivoire `#FAF9F5`, surfaces tonales `#F4F4F0` à `#E2E3DF`, vert sauge profond `#182A20` pour l'ancrage principal et sable terreux `#6E5B3F` pour les métadonnées et accents.
- **Règles d'accessibilité :** Tous les couples `<role>` / `on-<role>` respectent un ratio de contraste WCAG AA >= 4.5:1. Les couleurs sémantiques (`error`) sont strictement réservées aux états d'erreur réseau ou de lecture.

```yaml
colors:
  brand-obsidian: "#121412"
  brand-sage: "#2E4035"
  brand-sand: "#C8B08E"
  brand-ivory: "#FAF9F5"
  light:
    primary: "#182A20"
    on-primary: "#FFFFFF"
    primary-container: "#2E4035"
    on-primary-container: "#D3E8D8"
    secondary: "#6E5B3F"
    on-secondary: "#FFFFFF"
    secondary-container: "#F9DFBA"
    on-secondary-container: "#3D2E15"
    tertiary: "#372022"
    on-tertiary: "#FFFFFF"
    tertiary-container: "#4F3537"
    on-tertiary-container: "#FFDADB"
    error: "#BA1A1A"
    on-error: "#FFFFFF"
    error-container: "#FFDAD6"
    on-error-container: "#410002"
    background: "#FAF9F5"
    on-background: "#1A1C1A"
    surface: "#FAF9F5"
    surface-dim: "#DADAD6"
    surface-bright: "#FAF9F5"
    surface-container-lowest: "#FFFFFF"
    surface-container-low: "#F4F4F0"
    surface-container: "#EEEEEA"
    surface-container-high: "#E8E8E4"
    surface-container-highest: "#E2E3DF"
    on-surface: "#1A1C1A"
    surface-variant: "#DFE4DE"
    on-surface-variant: "#434844"
    outline: "#737873"
    outline-variant: "#C3C8C2"
    inverse-surface: "#2F312E"
    inverse-on-surface: "#F1F1ED"
    inverse-primary: "#B7CCBD"
  dark:
    primary: "#B7CCBD"
    on-primary: "#23342A"
    primary-container: "#2E4035"
    on-primary-container: "#D3E8D8"
    secondary: "#DCC3A0"
    on-secondary: "#3D2E15"
    secondary-container: "#554429"
    on-secondary-container: "#F9DFBA"
    tertiary: "#E3BDBF"
    on-tertiary: "#422A2C"
    tertiary-container: "#4F3537"
    on-tertiary-container: "#FFDADB"
    error: "#FFB4AB"
    on-error: "#690005"
    error-container: "#93000A"
    on-error-container: "#FFDAD6"
    background: "#121412"
    on-background: "#E2E3DF"
    surface: "#121412"
    surface-dim: "#121412"
    surface-bright: "#383A37"
    surface-container-lowest: "#0D0F0D"
    surface-container-low: "#1A1C1A"
    surface-container: "#1E201E"
    surface-container-high: "#292A28"
    surface-container-highest: "#333533"
    on-surface: "#E2E3DF"
    surface-variant: "#434844"
    on-surface-variant: "#C3C8C2"
    outline: "#8D928D"
    outline-variant: "#434844"
    inverse-surface: "#E2E3DF"
    inverse-on-surface: "#2F312E"
    inverse-primary: "#506356"
```

## Typography

Le système typographique associe **Playfair** (empattement éditorial expressif pour les titres d'épisodes, citations et réflexions), **Poppins** (linéale géométrique lisible pour la navigation, les descriptions et les contrôles) et **Source Code Pro** (chasse fixe pour les durées, vitesses de lecture et repères temporels avec `tabular-nums`).

- **Échelle mobile obligatoire :** Tout niveau dépassant `32px` possède son équivalent `-mobile` (`<= 32px`) utilisé systématiquement sur les écrans mobiles (`390px`).
- **Icônes :** Material Symbols Outlined (correspondance directe avec `Icons.*` / `material_symbols_icons` dans Flutter), trait uniforme, sans emojis décoratifs.

```yaml
typography:
  display-lg:
    fontFamily: "Playfair"
    fontSize: 40px
    fontWeight: 600
    lineHeight: 46px
    letterSpacing: -0.5px
  display-lg-mobile:
    fontFamily: "Playfair"
    fontSize: 30px
    fontWeight: 600
    lineHeight: 36px
    letterSpacing: -0.25px
  headline-lg:
    fontFamily: "Playfair"
    fontSize: 34px
    fontWeight: 500
    lineHeight: 42px
    letterSpacing: -0.25px
  headline-lg-mobile:
    fontFamily: "Playfair"
    fontSize: 24px
    fontWeight: 500
    lineHeight: 30px
    letterSpacing: -0.15px
  headline-md:
    fontFamily: "Playfair"
    fontSize: 22px
    fontWeight: 500
    lineHeight: 28px
    letterSpacing: 0px
  title-lg:
    fontFamily: "Poppins"
    fontSize: 18px
    fontWeight: 500
    lineHeight: 24px
    letterSpacing: 0px
  title-md:
    fontFamily: "Poppins"
    fontSize: 16px
    fontWeight: 500
    lineHeight: 22px
    letterSpacing: 0.1px
  body-lg:
    fontFamily: "Poppins"
    fontSize: 16px
    fontWeight: 400
    lineHeight: 25px
    letterSpacing: 0.15px
  body-md:
    fontFamily: "Poppins"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 21px
    letterSpacing: 0.15px
  label-lg:
    fontFamily: "Poppins"
    fontSize: 14px
    fontWeight: 500
    lineHeight: 20px
    letterSpacing: 0.2px
  label-sm:
    fontFamily: "Poppins"
    fontSize: 12px
    fontWeight: 500
    lineHeight: 16px
    letterSpacing: 0.4px
  mono-sm:
    fontFamily: "Source Code Pro"
    fontSize: 12px
    fontWeight: 500
    lineHeight: 16px
    letterSpacing: 0.3px
```

## Layout & Spacing

L'architecture repose sur une grille fluide à **4 colonnes** sur mobile (`390px`), avec des marges latérales généreuses de `24px` (`page-margin`) et un rythme strict basé sur un pas de **8px** (demi-pas de `4px` pour les micro-ajustements).

- **Ergonomie à une main :** Les actions primaires (barre de navigation inférieure à 3 onglets : *Sanctuaire*, *Catalogue*, *Thèmes* ; mini-lecteur persistant ; contrôles de lecture dans le lecteur plein écran) sont regroupées dans le tiers inférieur de l'écran.
- **Zones de sécurité (Android & iOS) :** Encapsulation systématique dans `SafeArea` (Flutter) pour respecter l'encoche supérieure et la barre système inférieure, avec un dégagement minimal de `160px` en bas des listes défilantes lorsque le mini-lecteur est actif.
- **Comportement adaptatif (*Responsive*) :** Sur mobile (`< 600px`), colonne unique fluide avec marges de `24px`. Sur tablette ou écran pliable (`>= 600px`), la colonne éditoriale est centrée avec une largeur maximale de `560px` (`ConstrainedBox(maxWidth: 560)`) afin de préserver la longueur de ligne optimale (45–75 caractères).

```yaml
spacing:
  gutter-xs: 4px
  gutter-sm: 8px
  gutter-md: 16px
  gutter-lg: 24px
  gutter-xl: 32px
  section: 40px
  page-margin: 24px
```

## Elevation & Depth

Noema adopte une **hiérarchie par couches tonales** (*Tonal Layering*), fidèle à Material 3 et au rendu natif Flutter sans flou d'arrière-plan (`BackdropFilter` proscrit) ni ombres portées lourdes :

- Le fond de base (`surface`) accueille les titres et le texte éditorial directement sur la toile.
- Les blocs regroupés et le mini-lecteur utilisent `surface-container-low` ou `surface-container`, séparés au besoin par un filet discret `outline-variant` à faible opacité.
- Aucun effet de glassmorphisme, aucune lueur néon, aucune bordure épaisse, aucun dégradé bleu ou violet.

## Iconography

- **Bibliothèque :** Material Symbols Outlined (correspondance directe avec `material_symbols_icons` ou `Icons.*` dans Flutter), épaisseur de trait uniforme (`weight: 400`), style plein (`FILL: 1`) réservé à l'onglet actif et au bouton lecture/pause.
- **Tailles :** `20px` pour les icônes inline, `24px` pour la navigation et les actions d'en-tête, `32px` pour le bouton principal du lecteur.
- **Cibles tactiles :** Toute icône interactive est inscrite dans un `SizedBox(width: 48, height: 48)` minimum.
- **Indicateurs temporels :** Les reculs de `15 s` et avances de `30 s` affichent explicitement `-15s` et `+30s` en chasse fixe (`tabular-nums`) pour éviter toute ambiguïté.

## Shapes

Les rayons d'angle traduisent la retenue éditoriale : des coins légèrement adoucis (`8px` à `12px`) pour les pochettes d'épisodes et les cartes, des formes pilules (`9999px`) uniquement pour les puces de filtres, les boutons d'action principaux et les curseurs de lecture.

```yaml
rounded:
  sm: 4px
  DEFAULT: 8px
  md: 12px
  lg: 16px
  xl: 24px
  full: 9999px
```

## Interaction & Playback States

Chaque composant et contrôle audio communique son état par **au moins deux signaux** (icône + libellé ou forme, jamais la couleur seule) :

- **États d'interface :** Repos (`default`), appui tactile (`InkWell` / opacité `0.85`), focus clavier/lecteur d'écran (`focus-visible` avec anneau `secondary` de `2px`), désactivé (`opacity: 0.5`, non cliquable).
- **États du lecteur audio :**
  1. **En lecture :** Icône `pause`, barre de progression active, mention textuelle `En lecture`.
  2. **En pause :** Icône `play_arrow`, mention `En pause`.
  3. **Mise en mémoire tampon / Chargement :** Indicateur circulaire sobre + mention `Chargement audio…`, contrôles de saut temporairement désactivés.
  4. **Audio indisponible :** Icône `error_outline` sur conteneur `error-container`, message explicite et bouton `Réessayer`.
  5. **Écoute terminée :** Progression à `100 %`, mention `Écoute terminée`, action principale basculée vers `Réécouter`.

## Accessibility Requirements (WCAG 2.2 AA)

- **Contraste :** Minimum `4.5:1` pour tout texte courant et métadonnée, `3:1` pour les grands titres (`>= 24px`) et les composants graphiques (curseur, bordures actives).
- **Mise à l'échelle du texte :** Compatibilité totale avec `MediaQuery.textScalerOf(context)` dans Flutter — aucun conteneur contenant du texte ne fixe de hauteur rigide (`minHeight` uniquement, `maxLines` généreux, pas de troncature sur les titres principaux).
- **Cibles tactiles :** `48×48dp` minimum pour tous les boutons, onglets et contrôles de lecture.
- **Mouvement réduit :** Respect strict de `MediaQuery.disableAnimationsOf(context)` (`prefers-reduced-motion`).

## Motion & Micro-interaction

Le mouvement est lent, posé et discret — à l'image d'une page que l'on tourne, jamais d'une animation de divertissement. Dans Flutter, ces durées et courbes correspondent à `Curves.easeOutCubic` et `Curves.easeInOutCubic`.

- **Ce qui bouge :** Transitions d'ouverture du lecteur plein écran (`showModalBottomSheet` ou route verticale), bascule lecture/pause, changement de thème clair/sombre et états de chargement par pulsation douce d'opacité.
- **Ce qui reste immobile :** Aucune boucle décorative, aucun rebond élastique, aucune animation de mise en page.

```yaml
motion:
  state-change:
    duration: 150ms
    delay: 0ms
    timingFunction: ease-out
  surface-enter:
    duration: 300ms
    delay: 0ms
    timingFunction: cubic-bezier(0.2, 0, 0, 1)
  surface-exit:
    duration: 200ms
    delay: 0ms
    timingFunction: cubic-bezier(0.3, 0, 1, 1)
```

## Voice & Content Strategy

- **Ton de voix :** Calme, précis, littéraire sans être pédant. Exemples : *« Reprendre l'écoute »*, *« Explorer les thèmes »*, *« Aucune connexion disponible pour le moment »*. Sont bannis les anglicismes marketing, les points d'exclamation excessifs et les injonctions pressantes.
- **Casse :** Casse de phrase (*Sentence case*) pour tous les titres, boutons et libellés.
- **Terminologie :** Utiliser *« Épisode »*, *« Thème »*, *« Réflexion »*, *« Sanctuaire »*. Ne pas mélanger *podcast*, *émission* et *chapitre* pour désigner la même entité.
- **Libellés d'action :** Toujours orientés vers l'action concrète (*« Écouter l'épisode »*, *« Réessayer la connexion »*, *« Partager la réflexion »*).
- **Chiffres et durées :** Format tabulaire `42 min`, `14:28 / 48:10`, vitesse `1.0×`, `1.25×`, `1.5×`.

## Components

Component implementations live as individual HTML sticker sheet files in
`components/`. Each file contains the canonical, styled HTML components with
`<!-- COMPONENT: name -->` comment markers. Read each file before use.

- **Button** → `@components/button.html` — `button-primary`, `button-icon`, `button-with-icon`
- **Card** → `@components/card.html` — `card-elevated`, `card-action`, `card-interactive`, `card-interactive-2`
- **List** → `@components/list.html` — `list-single`, `list-two-line`, `list-leading-icon`, `list-trailing-action`, `list-interactive`, `list-interactive-2`
- **Searchbar** → `@components/searchbar.html` — `searchbar-standard`, `searchbar-with-suggestions`
- **Typography** → `@components/typography.html` — `typography-display`, `typography-body`, `typography-label`
