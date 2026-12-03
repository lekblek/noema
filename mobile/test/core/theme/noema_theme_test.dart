import 'package:flutter_test/flutter_test.dart';
import 'package:material_ui/material_ui.dart';
import 'package:noema/core/theme/noema_colors.dart';
import 'package:noema/core/theme/noema_theme.dart';
import 'package:noema/core/theme/noema_tokens.dart';
import 'package:noema/core/theme/noema_typography.dart';

double _contrast(Color first, Color second) {
  final a = first.computeLuminance();
  final b = second.computeLuminance();
  return a >= b ? (a + .05) / (b + .05) : (b + .05) / (a + .05);
}

List<Color> _roles(ColorScheme c) => [
  c.primary,
  c.onPrimary,
  c.primaryContainer,
  c.onPrimaryContainer,
  c.secondary,
  c.onSecondary,
  c.secondaryContainer,
  c.onSecondaryContainer,
  c.tertiary,
  c.onTertiary,
  c.tertiaryContainer,
  c.onTertiaryContainer,
  c.error,
  c.onError,
  c.errorContainer,
  c.onErrorContainer,
  c.surface,
  c.surfaceDim,
  c.surfaceBright,
  c.surfaceContainerLowest,
  c.surfaceContainerLow,
  c.surfaceContainer,
  c.surfaceContainerHigh,
  c.surfaceContainerHighest,
  c.onSurface,
  c.onSurfaceVariant,
  c.outline,
  c.outlineVariant,
  c.inverseSurface,
  c.onInverseSurface,
  c.inversePrimary,
];

List<Color> _hex(String hex) =>
    hex.split(' ').map((s) => Color(int.parse('FF$s', radix: 16))).toList();

void main() {
  test('the 31 documented Material roles are exact in each theme', () {
    expect(
      _roles(NoemaTheme.dark.colorScheme),
      _hex(
        'B7CCBD 23342A 2E4035 D3E8D8 DCC3A0 3D2E15 554429 F9DFBA E3BDBF 422A2C 4F3537 FFDADB FFB4AB 690005 93000A FFDAD6 121412 121412 383A37 0D0F0D 1A1C1A 1E201E 292A28 333533 E2E3DF C3C8C2 8D928D 434844 E2E3DF 2F312E 506356',
      ),
    );
    expect(
      _roles(NoemaTheme.light.colorScheme),
      _hex(
        '182A20 FFFFFF 2E4035 D3E8D8 6E5B3F FFFFFF F9DFBA 3D2E15 372022 FFFFFF 4F3537 FFDADB BA1A1A FFFFFF FFDAD6 410002 FAF9F5 DADAD6 FAF9F5 FFFFFF F4F4F0 EEEEEA E8E8E4 E2E3DF 1A1C1A 434844 737873 C3C8C2 2F312E F1F1ED B7CCBD',
      ),
    );
    expect([
      NoemaColors.brandObsidian,
      NoemaColors.brandSage,
      NoemaColors.brandSand,
      NoemaColors.brandIvory,
    ], _hex('121412 2E4035 C8B08E FAF9F5'));
  });

  for (final theme in [NoemaTheme.dark, NoemaTheme.light]) {
    test(
      '${theme.brightness.name} meets contrast targets for actual use pairs',
      () {
        final c = theme.colorScheme;
        final textPairs = {
          'primary': (c.onPrimary, c.primary),
          'primary container': (c.onPrimaryContainer, c.primaryContainer),
          'secondary': (c.onSecondary, c.secondary),
          'secondary container': (c.onSecondaryContainer, c.secondaryContainer),
          'tertiary': (c.onTertiary, c.tertiary),
          'tertiary container': (c.onTertiaryContainer, c.tertiaryContainer),
          'error': (c.onError, c.error),
          'error container': (c.onErrorContainer, c.errorContainer),
          'inverse': (c.onInverseSurface, c.inverseSurface),
          'text surface': (c.onSurface, c.surface),
          'main card text': (c.onSurface, c.surfaceContainerLow),
          'metadata surface': (c.onSurfaceVariant, c.surface),
          'metadata card': (c.onSurfaceVariant, c.surfaceContainerLow),
          'warm accent': (c.secondary, c.surface),
          'warm accent card': (c.secondary, c.surfaceContainerLow),
        };
        for (final MapEntry(key: label, value: (foreground, background))
            in textPairs.entries) {
          expect(
            _contrast(foreground, background),
            greaterThanOrEqualTo(4.5),
            reason: label,
          );
        }
        expect(
          _contrast(c.outline, c.surfaceContainerLow),
          greaterThanOrEqualTo(3),
          reason: 'Bordure de champ',
        );
        expect(
          _contrast(c.secondary, c.surfaceContainerLow),
          greaterThanOrEqualTo(3),
          reason: 'Anneau de focus',
        );
        expect(theme.useMaterial3, isTrue);
        expect(
          theme.filledButtonTheme.style?.minimumSize?.resolve({}),
          const Size.square(48),
        );
      },
    );
  }

  test(
    'type sizes, weights, line heights and figures follow design tokens',
    () {
      final styles = <(TextStyle, String, double, double, FontWeight, double)>[
        (NoemaTypography.display, 'Playfair', 40, 46, FontWeight.w600, -.5),
        (
          NoemaTypography.displayMobile,
          'Playfair',
          30,
          36,
          FontWeight.w600,
          -.25,
        ),
        (NoemaTypography.headline, 'Playfair', 34, 42, FontWeight.w500, -.25),
        (
          NoemaTypography.headlineMobile,
          'Playfair',
          24,
          30,
          FontWeight.w500,
          -.15,
        ),
        (
          NoemaTypography.headlineMedium,
          'Playfair',
          22,
          28,
          FontWeight.w500,
          0,
        ),
        (NoemaTypography.titleLarge, 'Poppins', 18, 24, FontWeight.w500, 0),
        (NoemaTypography.titleMedium, 'Poppins', 16, 22, FontWeight.w500, .1),
        (NoemaTypography.bodyLarge, 'Poppins', 16, 25, FontWeight.w400, .15),
        (NoemaTypography.bodyMedium, 'Poppins', 14, 21, FontWeight.w400, .15),
        (NoemaTypography.labelLarge, 'Poppins', 14, 20, FontWeight.w500, .2),
        (NoemaTypography.labelSmall, 'Poppins', 12, 16, FontWeight.w500, .4),
        (
          NoemaTypography.monoSmall,
          'Source Code Pro',
          12,
          16,
          FontWeight.w500,
          .3,
        ),
      ];
      for (final (style, family, size, line, weight, spacing) in styles) {
        expect(style.fontFamily, family);
        expect(style.fontSize, size);
        expect(style.height! * size, closeTo(line, .001));
        expect(style.fontWeight, weight);
        expect(style.letterSpacing, spacing);
      }
      expect(
        NoemaTypography.monoSmall.fontFeatures,
        contains(const FontFeature.tabularFigures()),
      );
    },
  );

  test('spacing, radii and motion constants', () {
    expect(
      [
        NoemaSpacing.xs,
        NoemaSpacing.sm,
        NoemaSpacing.md,
        NoemaSpacing.lg,
        NoemaSpacing.xl,
        NoemaSpacing.section,
        NoemaSpacing.pageMargin,
      ],
      [4, 8, 16, 24, 32, 40, 24],
    );
    expect(
      [
        NoemaRadii.sm,
        NoemaRadii.standard,
        NoemaRadii.md,
        NoemaRadii.lg,
        NoemaRadii.xl,
        NoemaRadii.full,
      ],
      [4, 8, 12, 16, 24, 9999],
    );
    expect(
      [
        NoemaMotion.stateChange,
        NoemaMotion.surfaceEnter,
        NoemaMotion.surfaceExit,
      ].map((d) => d.inMilliseconds),
      [150, 300, 200],
    );
  });
}
