import 'package:material_ui/material_ui.dart';

abstract final class NoemaColors {
  static const brandObsidian = Color(0xFF121412);
  static const brandSage = Color(0xFF2E4035);
  static const brandSand = Color(0xFFC8B08E);
  static const brandIvory = Color(0xFFFAF9F5);

  // Surface variant in the original Stitch palette. Native M3 layers use
  // surfaceContainer roles, while text keeps the documented onSurfaceVariant.
  static const darkSurfaceVariant = Color(0xFF434844);
  static const lightSurfaceVariant = Color(0xFFDFE4DE);

  static const dark = ColorScheme(
    brightness: Brightness.dark,
    primary: Color(0xFFB7CCBD),
    onPrimary: Color(0xFF23342A),
    primaryContainer: Color(0xFF2E4035),
    onPrimaryContainer: Color(0xFFD3E8D8),
    secondary: Color(0xFFDCC3A0),
    onSecondary: Color(0xFF3D2E15),
    secondaryContainer: Color(0xFF554429),
    onSecondaryContainer: Color(0xFFF9DFBA),
    tertiary: Color(0xFFE3BDBF),
    onTertiary: Color(0xFF422A2C),
    tertiaryContainer: Color(0xFF4F3537),
    onTertiaryContainer: Color(0xFFFFDADB),
    error: Color(0xFFFFB4AB),
    onError: Color(0xFF690005),
    errorContainer: Color(0xFF93000A),
    onErrorContainer: Color(0xFFFFDAD6),
    surface: Color(0xFF121412),
    surfaceDim: Color(0xFF121412),
    surfaceBright: Color(0xFF383A37),
    surfaceContainerLowest: Color(0xFF0D0F0D),
    surfaceContainerLow: Color(0xFF1A1C1A),
    surfaceContainer: Color(0xFF1E201E),
    surfaceContainerHigh: Color(0xFF292A28),
    surfaceContainerHighest: Color(0xFF333533),
    onSurface: Color(0xFFE2E3DF),
    onSurfaceVariant: Color(0xFFC3C8C2),
    outline: Color(0xFF8D928D),
    outlineVariant: Color(0xFF434844),
    inverseSurface: Color(0xFFE2E3DF),
    onInverseSurface: Color(0xFF2F312E),
    inversePrimary: Color(0xFF506356),
    surfaceTint: Colors.transparent,
  );

  static const light = ColorScheme(
    brightness: Brightness.light,
    primary: Color(0xFF182A20),
    onPrimary: Color(0xFFFFFFFF),
    primaryContainer: Color(0xFF2E4035),
    onPrimaryContainer: Color(0xFFD3E8D8),
    secondary: Color(0xFF6E5B3F),
    onSecondary: Color(0xFFFFFFFF),
    secondaryContainer: Color(0xFFF9DFBA),
    onSecondaryContainer: Color(0xFF3D2E15),
    tertiary: Color(0xFF372022),
    onTertiary: Color(0xFFFFFFFF),
    tertiaryContainer: Color(0xFF4F3537),
    onTertiaryContainer: Color(0xFFFFDADB),
    error: Color(0xFFBA1A1A),
    onError: Color(0xFFFFFFFF),
    errorContainer: Color(0xFFFFDAD6),
    onErrorContainer: Color(0xFF410002),
    surface: Color(0xFFFAF9F5),
    surfaceDim: Color(0xFFDADAD6),
    surfaceBright: Color(0xFFFAF9F5),
    surfaceContainerLowest: Color(0xFFFFFFFF),
    surfaceContainerLow: Color(0xFFF4F4F0),
    surfaceContainer: Color(0xFFEEEEEA),
    surfaceContainerHigh: Color(0xFFE8E8E4),
    surfaceContainerHighest: Color(0xFFE2E3DF),
    onSurface: Color(0xFF1A1C1A),
    onSurfaceVariant: Color(0xFF434844),
    outline: Color(0xFF737873),
    outlineVariant: Color(0xFFC3C8C2),
    inverseSurface: Color(0xFF2F312E),
    onInverseSurface: Color(0xFFF1F1ED),
    inversePrimary: Color(0xFFB7CCBD),
    surfaceTint: Colors.transparent,
  );
}
