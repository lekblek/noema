# Inventaire des ressources graphiques (Asset Inventory)

## 1. Polices typographiques (à embarquer dans `mobile/assets/fonts/`)

| Famille | Source légale | Fichiers requis |
| :--- | :--- | :--- |
| **Playfair** | Google Fonts (SIL OFL 1.1) | `Playfair-Regular.ttf`, `Playfair-Medium.ttf`, `Playfair-SemiBold.ttf`, `Playfair-Italic.ttf`, `Playfair-MediumItalic.ttf` |
| **Poppins** | Google Fonts (SIL OFL 1.1) | `Poppins-Regular.ttf`, `Poppins-Medium.ttf` |
| **Source Code Pro** | Google Fonts (SIL OFL 1.1) | `SourceCodePro-Regular.ttf`, `SourceCodePro-Medium.ttf` |

## 2. Iconographie et emblèmes

- **Icônes UI** : `material_symbols_icons` (Apache 2.0) ou jeu Material Icons embarqué avec fallback explicite pour chaque symbole utilisé dans Stitch :
  - `spa`, `library_books`, `interests`, `search`, `tune`, `arrow_back`, `arrow_forward`, `chevron_right`, `close`, `play_arrow`, `pause`, `replay`, `forward_30`, `speed`, `ios_share` / `share`, `keyboard_arrow_down`, `article`, `error_outline`, `hourglass_top`, `play_disabled`, `search_off`, `cloud_off`.
- **Emblème Noema** : dessiné vectoriellement en Dart (`CustomPainter`) + icône d'application générée proprement pour Android (adaptive icon fond `#121412` / `#2E4035`) et iOS.

## 3. Couvertures d'épisodes

- **Problème identifié dans l'audit** : les 5 URLs `https://lh3.googleusercontent.com/aida/...` présentes dans les maquettes Stitch sont temporaires et ne doivent **pas** être utilisées en production.
- **Stratégie MVP** :
  1. Jeu de couvertures locales de démonstration libres de droits / générées pour les tests locaux (`data/seed/covers/`), ingérées via `tools/publisher/` dans `storage/media/covers/`.
  2. En production, couvertures servies depuis **Google Cloud Storage** au format WebP/JPEG optimisé (`800×800px`, sans métadonnées EXIF).
  3. Asset de repli embarqué (`mobile/assets/images/cover_fallback.png` ou widget vectoriel `NoemaCoverPlaceholder`) affiché en cas d'image manquante ou hors-ligne non cachée.
