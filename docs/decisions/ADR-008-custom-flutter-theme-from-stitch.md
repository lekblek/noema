# ADR-008 : Reconstruction native Material 3 du design Stitch (avec correctifs WCAG AA)

- **Statut** : Acceptée
- **Date** : 2026-12-03

## Contexte
Les exports Google Stitch (`design/stitch/`) sont en HTML/Tailwind avec polices Google Fonts distantes, images temporaires `lh3.googleusercontent.com/aida/...`, et quelques écarts WCAG AA (contraste `#737873` en clair ~4.27:1, certaines puces/icônes à `36px`).

## Décision
1. Reconstruire 100 % des écrans en **widgets Flutter natifs** Material 3 avec `ColorScheme` et `ThemeExtension` fidèles aux jetons Stitch (sans `WebView`, sans `BackdropFilter`).
2. Embarquer les polices `Playfair`, `Poppins`, `Source Code Pro` (SIL OFL 1.1) dans les assets Flutter.
3. Corriger les écarts WCAG AA : cibles tactiles >= `48×48dp` et texte clair `12px` sur `onSurfaceVariant` / `secondary`.
4. Exclure les éléments de prévisualisation QA présents dans les HTML et remplacer les URLs temporaires `aida` par nos médias propres.
