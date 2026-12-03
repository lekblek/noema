# Correspondance Stitch → Flutter (Mapping Guide)

## 1. Correspondance des jetons vers Material 3

| Élément Stitch | Implémentation Flutter (`mobile/lib/core/theme/`) |
| :--- | :--- |
| `colors.light` / `colors.dark` | `ColorScheme.fromSeed` **interdit** ; instancier explicitement `ColorScheme(brightness: ..., ...)` avec les 30+ valeurs exactes du design system |
| `surface-container-*` | Propriétés natives M3 de `ColorScheme` (`surfaceContainerLowest`, `surfaceContainerLow`, `surfaceContainer`, `surfaceContainerHigh`, `surfaceContainerHighest`) |
| `typography.*` | `TextTheme` personnalisé + `NoemaTypographyExtension` (`ThemeExtension`) pour `displayLgMobile`, `headlineLgMobile`, `monoSm` |
| `tabular-nums` | `fontFeatures: [FontFeature.tabularFigures()]` sur `monoSm` |
| `spacing.*` | Classe statique `NoemaSpacing` (`xs`, `sm`, `md`, `lg`, `xl`, `section`, `pageMargin`) |
| `rounded.*` | Classe statique `NoemaRadii` + `RoundedRectangleBorder` sur `CardThemeData` et `FilledButtonThemeData` |

## 2. Correspondance des patterns CSS vers Widgets

| Pattern HTML / Tailwind | Équivalent Flutter natif |
| :--- | :--- |
| `max-w-md mx-auto` | `Center(child: ConstrainedBox(constraints: BoxConstraints(maxWidth: 560), child: ...))` sur `width >= 600` |
| `min-h-[884px]` | `Scaffold` + `SafeArea` (aucune hauteur figée) |
| `backdrop-blur` | **Interdit** (ne pas utiliser `BackdropFilter`) ; surface opaque `surfaceContainerLow` |
| `border border-*-outline-variant/40` | `BorderSide(color: colorScheme.outlineVariant.withValues(alpha: 0.4), width: 1)` |
| `divide-y divide-*-outline-variant/30` | `ListView.separated` avec `Divider(height: 1, thickness: 1, color: colorScheme.outlineVariant.withValues(alpha: 0.3))` |
| `line-clamp-1` / `line-clamp-2` | `Text(..., maxLines: 1, overflow: TextOverflow.ellipsis)` (jamais sur les titres principaux) |
| `svg` emblème Noema | `CustomPainter` (`NoemaEmblemPainter`) |
| `input[type=range]` lecteur | `SliderTheme` personnalisé (piste active `primary`, inactive `surfaceContainerHighest`, pouce rond discret) |
| `role="switch"` Paramètres | `Switch.adaptive` ou `Switch` stylé M3 selon la palette Noema |
