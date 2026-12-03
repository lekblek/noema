# Jetons de design (Design Tokens)

Tous les jetons ci-dessous sont extraits directement de `design/stitch/noema_design_system.md` et des configurations Tailwind de `design/stitch/*/code.html`, avec les corrections WCAG AA documentées dans [stitch-export-audit.md](./stitch-export-audit.md).

## 1. Couleurs de marque

| Jeton | Hex | Usage |
| :--- | :--- | :--- |
| `brandObsidian` | `#121412` | Toile de fond sombre (jamais `#000000`) |
| `brandSage` | `#2E4035` | Conteneur primaire identitaire |
| `brandSand` | `#C8B08E` | Accent chaud éditorial de référence |
| `brandIvory` | `#FAF9F5` | Toile de fond claire papier |

## 2. ColorScheme — Thème Sombre (défaut) & Thème Clair

| Rôle Material 3 | Sombre (`dark`) | Clair (`light`) |
| :--- | :--- | :--- |
| `primary` | `#B7CCBD` | `#182A20` |
| `onPrimary` | `#23342A` | `#FFFFFF` |
| `primaryContainer` | `#2E4035` | `#2E4035` |
| `onPrimaryContainer` | `#D3E8D8` | `#D3E8D8` |
| `secondary` | `#DCC3A0` | `#6E5B3F` |
| `onSecondary` | `#3D2E15` | `#FFFFFF` |
| `secondaryContainer` | `#554429` | `#F9DFBA` |
| `onSecondaryContainer` | `#F9DFBA` | `#3D2E15` |
| `tertiary` | `#E3BDBF` | `#372022` |
| `onTertiary` | `#422A2C` | `#FFFFFF` |
| `tertiaryContainer` | `#4F3537` | `#4F3537` |
| `onTertiaryContainer` | `#FFDADB` | `#FFDADB` |
| `error` | `#FFB4AB` | `#BA1A1A` |
| `onError` | `#690005` | `#FFFFFF` |
| `errorContainer` | `#93000A` | `#FFDAD6` |
| `onErrorContainer` | `#FFDAD6` | `#410002` |
| `surface` | `#121412` | `#FAF9F5` |
| `surfaceDim` | `#121412` | `#DADAD6` |
| `surfaceBright` | `#383A37` | `#FAF9F5` |
| `surfaceContainerLowest` | `#0D0F0D` | `#FFFFFF` |
| `surfaceContainerLow` | `#1A1C1A` | `#F4F4F0` |
| `surfaceContainer` | `#1E201E` | `#EEEEEA` |
| `surfaceContainerHigh` | `#292A28` | `#E8E8E4` |
| `surfaceContainerHighest` | `#333533` | `#E2E3DF` |
| `onSurface` | `#E2E3DF` | `#1A1C1A` |
| `onSurfaceVariant` | `#C3C8C2` | `#434844` |
| `outline` | `#8D928D` | `#737873` *(bordures/icônes non-texte uniquement)* |
| `outlineVariant` | `#434844` | `#C3C8C2` |
| `inverseSurface` | `#E2E3DF` | `#2F312E` |
| `onInverseSurface` | `#2F312E` | `#F1F1ED` |
| `inversePrimary` | `#506356` | `#B7CCBD` |

## 3. Échelle typographique

| Jeton | Famille | Taille | Poids | Hauteur de ligne | Interlettrage | Usage principal |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `displayLg` | Playfair | `40sp` | 600 | `46sp` | `-0.5` | Titres larges tablette |
| `displayLgMobile` | Playfair | `30sp` | 600 | `36sp` | `-0.25` | Titre à la une, titre fiche épisode, Splash |
| `headlineLg` | Playfair | `34sp` | 500 | `42sp` | `-0.25` | En-tête section tablette |
| `headlineLgMobile` | Playfair | `24sp` | 500 | `30sp` | `-0.15` | Titre lecteur, paramètres, sous-sections |
| `headlineMd` | Playfair | `22sp` | 500 | `28sp` | `0.0` | Marque header, citations (italic), thèmes |
| `titleLg` | Poppins | `18sp` | 500 | `24sp` | `0.0` | Sous-titres majeurs |
| `titleMd` | Poppins | `16sp` | 500 | `22sp` | `0.1` | Titres de cartes et mini-lecteur |
| `bodyLg` | Poppins | `16sp` | 400 | `25sp` | `0.15` | Argument philosophique |
| `bodyMd` | Poppins | `14sp` | 400 | `21sp` | `0.15` | Résumés, descriptions, listes |
| `labelLg` | Poppins | `14sp` | 500 | `20sp` | `0.2` | Boutons primaires/secondaires, liens d'action |
| `labelSm` | Poppins | `12sp` | 500 | `16sp` | `0.4` | Sur-titres, onglets nav, puces |
| `monoSm` | Source Code Pro | `12sp` | 500 | `16sp` | `0.3` | Durées, timecodes (`tabular-nums`), `-15s/+30s`, `1.0×` |

## 4. Espacements, rayons et durées

- **Espacements (`NoemaSpacing`)** : `xs = 4`, `sm = 8`, `md = 16`, `lg = 24`, `xl = 32`, `section = 40`, `pageMargin = 24`.
- **Rayons (`NoemaRadii`)** : `sm = 4`, `default = 8`, `md = 12`, `lg = 16`, `xl = 24`, `full = 9999`.
- **Mouvement (`NoemaMotion`)** : `stateChange = 150ms` (`Curves.easeOut`), `surfaceEnter = 300ms` (`Cubic(0.2, 0, 0, 1)`), `surfaceExit = 200ms` (`Cubic(0.3, 0, 1, 1)`).
