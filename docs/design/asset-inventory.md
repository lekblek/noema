# Inventaire des ressources graphiques (Asset Inventory)

## 1. Polices typographiques (à embarquer dans `mobile/assets/fonts/`)

| Famille | Source légale | Fichiers requis |
| :--- | :--- | :--- |
| **Playfair** | [SIL OFL 1.1](https://raw.githubusercontent.com/google/fonts/main/ofl/playfair/OFL.txt) | Graisses 400, 500 et 600 et italique selon les jetons |
| **Poppins** | [SIL OFL 1.1](https://raw.githubusercontent.com/google/fonts/main/ofl/poppins/OFL.txt) | Graisses 400 et 500 |
| **Source Code Pro** | [SIL OFL 1.1](https://raw.githubusercontent.com/google/fonts/main/ofl/sourcecodepro/OFL.txt) | Graisses 400 et 500 et chiffres tabulaires |

Les familles et graisses sont le contrat graphique. Les noms physiques des fichiers dépendent de la version distribuée. En phase 03, relever les révisions de source, joindre les notices OFL et vérifier le rendu hors ligne.

## 2. Iconographie et emblèmes

- **Icônes UI** : `material_symbols_icons` (Apache 2.0) ou jeu Material Icons embarqué avec fallback explicite pour chaque symbole utilisé dans Stitch :
  - `spa`, `library_books`, `interests`, `search`, `tune`, `arrow_back`, `arrow_forward`, `chevron_right`, `close`, `play_arrow`, `pause`, `replay`, `forward_30`, `speed`, `ios_share` / `share`, `keyboard_arrow_down`, `article`, `error_outline`, `hourglass_top`, `play_disabled`, `search_off`, `cloud_off`.
- **Emblème Noema** : dessiné vectoriellement en Dart (`CustomPainter`) + icône d'application générée proprement pour Android (adaptive icon fond `#121412` / `#2E4035`) et iOS.

## 3. Couvertures d'épisodes

- **Problème identifié dans l'audit** : les 5 URLs `https://lh3.googleusercontent.com/aida/...` présentes dans les maquettes Stitch sont temporaires et ne doivent **pas** être utilisées en production.
- **Stratégie MVP** :
  1. Couvertures géométriques synthétiques générées par `noema-demo` dans le stockage média propre à la démonstration. [Jeu de démonstration](../../data/seed/README.md).
  2. En production, couvertures servies depuis **Google Cloud Storage** au format WebP produit par le CLI (`800×800px`, sans métadonnées EXIF).
  3. Asset de repli embarqué (`mobile/assets/images/cover_fallback.png` ou widget vectoriel `NoemaCoverPlaceholder`) affiché en cas d'image manquante ou hors-ligne non cachée.
