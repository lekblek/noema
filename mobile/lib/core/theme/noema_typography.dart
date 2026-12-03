import 'package:material_ui/material_ui.dart';

class NoemaTypography extends ThemeExtension<NoemaTypography> {
  const NoemaTypography({
    this.displayLgMobile = displayMobile,
    this.headlineLgMobile = headlineMobile,
    this.monoSm = monoSmall,
  });

  static const editorialFamily = 'Playfair';
  static const bodyFamily = 'Poppins';
  static const monoFamily = 'Source Code Pro';

  final TextStyle displayLgMobile;
  final TextStyle headlineLgMobile;
  final TextStyle monoSm;

  static const display = TextStyle(
    fontFamily: editorialFamily,
    fontWeight: FontWeight.w600,
    fontVariations: [FontVariation('wght', 600)],
    fontSize: 40,
    height: 46 / 40,
    letterSpacing: -0.5,
  );
  static const displayMobile = TextStyle(
    fontFamily: editorialFamily,
    fontWeight: FontWeight.w600,
    fontVariations: [FontVariation('wght', 600)],
    fontSize: 30,
    height: 36 / 30,
    letterSpacing: -0.25,
  );
  static const headline = TextStyle(
    fontFamily: editorialFamily,
    fontWeight: FontWeight.w500,
    fontVariations: [FontVariation('wght', 500)],
    fontSize: 34,
    height: 42 / 34,
    letterSpacing: -0.25,
  );
  static const headlineMobile = TextStyle(
    fontFamily: editorialFamily,
    fontWeight: FontWeight.w500,
    fontVariations: [FontVariation('wght', 500)],
    fontSize: 24,
    height: 30 / 24,
    letterSpacing: -0.15,
  );
  static const headlineMedium = TextStyle(
    fontFamily: editorialFamily,
    fontWeight: FontWeight.w500,
    fontVariations: [FontVariation('wght', 500)],
    fontSize: 22,
    height: 28 / 22,
    letterSpacing: 0,
  );
  static const titleLarge = TextStyle(
    fontFamily: bodyFamily,
    fontWeight: FontWeight.w500,
    fontSize: 18,
    height: 24 / 18,
    letterSpacing: 0,
  );
  static const titleMedium = TextStyle(
    fontFamily: bodyFamily,
    fontWeight: FontWeight.w500,
    fontSize: 16,
    height: 22 / 16,
    letterSpacing: 0.1,
  );
  static const bodyLarge = TextStyle(
    fontFamily: bodyFamily,
    fontWeight: FontWeight.w400,
    fontSize: 16,
    height: 25 / 16,
    letterSpacing: 0.15,
  );
  static const bodyMedium = TextStyle(
    fontFamily: bodyFamily,
    fontWeight: FontWeight.w400,
    fontSize: 14,
    height: 21 / 14,
    letterSpacing: 0.15,
  );
  static const labelLarge = TextStyle(
    fontFamily: bodyFamily,
    fontWeight: FontWeight.w500,
    fontSize: 14,
    height: 20 / 14,
    letterSpacing: 0.2,
  );
  static const labelSmall = TextStyle(
    fontFamily: bodyFamily,
    fontWeight: FontWeight.w500,
    fontSize: 12,
    height: 16 / 12,
    letterSpacing: 0.4,
  );
  static const monoSmall = TextStyle(
    fontFamily: monoFamily,
    fontWeight: FontWeight.w500,
    fontVariations: [FontVariation('wght', 500)],
    fontFeatures: [FontFeature.tabularFigures()],
    fontSize: 12,
    height: 16 / 12,
    letterSpacing: 0.3,
  );

  static const textTheme = TextTheme(
    displayLarge: display,
    displayMedium: displayMobile,
    displaySmall: headlineMobile,
    headlineLarge: headline,
    headlineMedium: headlineMedium,
    headlineSmall: headlineMobile,
    titleLarge: titleLarge,
    titleMedium: titleMedium,
    titleSmall: labelLarge,
    bodyLarge: bodyLarge,
    bodyMedium: bodyMedium,
    bodySmall: bodyMedium,
    labelLarge: labelLarge,
    labelMedium: labelSmall,
    labelSmall: labelSmall,
  );

  static NoemaTypography of(BuildContext context) =>
      Theme.of(context).extension<NoemaTypography>()!;

  @override
  NoemaTypography copyWith({
    TextStyle? displayLgMobile,
    TextStyle? headlineLgMobile,
    TextStyle? monoSm,
  }) => NoemaTypography(
    displayLgMobile: displayLgMobile ?? this.displayLgMobile,
    headlineLgMobile: headlineLgMobile ?? this.headlineLgMobile,
    monoSm: monoSm ?? this.monoSm,
  );

  @override
  NoemaTypography lerp(covariant NoemaTypography? other, double t) {
    if (other == null) return this;
    return NoemaTypography(
      displayLgMobile: TextStyle.lerp(
        displayLgMobile,
        other.displayLgMobile,
        t,
      )!,
      headlineLgMobile: TextStyle.lerp(
        headlineLgMobile,
        other.headlineLgMobile,
        t,
      )!,
      monoSm: TextStyle.lerp(monoSm, other.monoSm, t)!,
    );
  }
}
