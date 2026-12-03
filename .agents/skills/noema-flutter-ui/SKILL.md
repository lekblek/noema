---
name: noema-flutter-ui
description: >-
  Guides native Flutter UI implementation for Noema using the audited Stitch design system.
  Use when creating or modifying Flutter themes, screens, components, navigation, or audio UI.
---

# Noema Flutter UI Guidelines

## Non-Negotiable Constraints

1. **Native widgets only**: Never use `WebView` or embed HTML/CSS from `design/stitch/`.
2. **Preserve Stitch files**: Never modify `design/stitch/`.
3. **Design tokens**: Map directly to `ThemeData` (Material 3), `ColorScheme`, `TextTheme`, `ThemeExtension`, and spacing constants (`4`, `8`, `16`, `24`, `32`, `40`).
4. **No BackdropFilter / heavy shadows**: Use tonal surface layering (`surface`, `surfaceContainerLow`, `surfaceContainer`, `surfaceContainerHigh`, `surfaceContainerHighest`) and subtle `outlineVariant` borders.
5. **Typography**:
   - `Playfair` for `display` / `headline`
   - `Poppins` for `title` / `body` / `label`
   - `Source Code Pro` with `FontFeature.tabularFigures()` for durations, timestamps, skip badges (`-15s`, `+30s`), and playback speed (`1.0×`).
6. **Accessibility fixes over Stitch HTML**:
   - All interactive targets must be `>= 48×48dp` (including filter chips and clear buttons).
   - Light mode 12px metadata must use `onSurfaceVariant` (`#434844`) or `secondary` (`#6E5B3F`), never `outline` (`#737873`).
   - Support `MediaQuery.textScalerOf(context)` and `MediaQuery.disableAnimationsOf(context)`.
   - Express playback/network/empty states with both icon and French text label.
7. **Responsive**: Single fluid column with `24dp` horizontal margin on `< 600dp`; centered `ConstrainedBox(maxWidth: 560)` on `>= 600dp`.

## References

- [DESIGN.md](../../../DESIGN.md)
- [docs/design/stitch-export-audit.md](../../../docs/design/stitch-export-audit.md)
- [docs/design/flutter-design-mapping.md](../../../docs/design/flutter-design-mapping.md)
