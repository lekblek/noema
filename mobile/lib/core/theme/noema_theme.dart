import 'package:material_ui/material_ui.dart';

import 'noema_colors.dart';
import 'noema_tokens.dart';
import 'noema_typography.dart';

abstract final class NoemaTheme {
  static final dark = _create(NoemaColors.dark);
  static final light = _create(NoemaColors.light);

  static ThemeData _create(ColorScheme colors) {
    const pill = StadiumBorder();
    const minimum = Size.square(NoemaMetrics.touch);
    final text = NoemaTypography.textTheme.apply(
      bodyColor: colors.onSurface,
      displayColor: colors.onSurface,
    );
    final outline = OutlineInputBorder(
      borderRadius: BorderRadius.circular(NoemaRadii.full),
      borderSide: BorderSide(color: colors.outline),
    );
    final commonButton = ButtonStyle(
      minimumSize: const WidgetStatePropertyAll(minimum),
      tapTargetSize: MaterialTapTargetSize.padded,
      padding: const WidgetStatePropertyAll(
        EdgeInsets.symmetric(
          horizontal: NoemaSpacing.lg,
          vertical: NoemaSpacing.sm,
        ),
      ),
      textStyle: const WidgetStatePropertyAll(NoemaTypography.labelLarge),
      shape: const WidgetStatePropertyAll(pill),
      animationDuration: NoemaMotion.stateChange,
      elevation: const WidgetStatePropertyAll(0),
    );

    return ThemeData(
      useMaterial3: true,
      colorScheme: colors,
      scaffoldBackgroundColor: colors.surface,
      textTheme: text,
      extensions: const [NoemaTypography()],
      splashFactory: NoSplash.splashFactory,
      focusColor: colors.secondary.withValues(alpha: .14),
      materialTapTargetSize: MaterialTapTargetSize.padded,
      appBarTheme: AppBarThemeData(
        backgroundColor: colors.surface,
        foregroundColor: colors.onSurface,
        surfaceTintColor: Colors.transparent,
        elevation: 0,
        scrolledUnderElevation: 0,
        titleTextStyle: text.headlineMedium,
      ),
      filledButtonTheme: FilledButtonThemeData(
        style: commonButton.copyWith(
          foregroundColor: _foreground(colors, colors.onPrimary),
          backgroundColor: WidgetStateProperty.resolveWith(
            (states) => states.contains(WidgetState.disabled)
                ? colors.surfaceContainerHighest
                : colors.primary,
          ),
          overlayColor: _overlay(colors.onPrimary),
          side: _buttonBorder(colors, null),
        ),
      ),
      outlinedButtonTheme: OutlinedButtonThemeData(
        style: commonButton.copyWith(
          foregroundColor: _foreground(colors, colors.onSurface),
          side: _buttonBorder(colors, colors.outline),
          overlayColor: _overlay(colors.onSurface),
        ),
      ),
      iconButtonTheme: IconButtonThemeData(
        style: ButtonStyle(
          minimumSize: const WidgetStatePropertyAll(minimum),
          fixedSize: const WidgetStatePropertyAll(minimum),
          tapTargetSize: MaterialTapTargetSize.padded,
          foregroundColor: _foreground(colors, colors.onSurfaceVariant),
          overlayColor: _overlay(colors.onSurface),
          side: _buttonBorder(colors, null),
          shape: const WidgetStatePropertyAll(pill),
          animationDuration: NoemaMotion.stateChange,
        ),
      ),
      cardTheme: CardThemeData(
        color: colors.surfaceContainerLow,
        surfaceTintColor: Colors.transparent,
        elevation: 0,
        margin: EdgeInsets.zero,
        shape: RoundedRectangleBorder(
          borderRadius: BorderRadius.circular(NoemaRadii.md),
          side: BorderSide(color: colors.outlineVariant.withValues(alpha: .4)),
        ),
      ),
      inputDecorationTheme: InputDecorationThemeData(
        filled: true,
        fillColor: colors.surfaceContainerLow,
        border: outline,
        enabledBorder: outline,
        focusedBorder: outline.copyWith(
          borderSide: BorderSide(color: colors.secondary, width: 2),
        ),
        errorBorder: outline.copyWith(
          borderSide: BorderSide(color: colors.error),
        ),
        focusedErrorBorder: outline.copyWith(
          borderSide: BorderSide(color: colors.error, width: 2),
        ),
        hintStyle: text.bodyMedium?.copyWith(color: colors.onSurfaceVariant),
        labelStyle: text.labelLarge?.copyWith(color: colors.onSurfaceVariant),
        errorStyle: text.labelSmall?.copyWith(color: colors.error),
        contentPadding: const EdgeInsets.symmetric(vertical: NoemaSpacing.md),
        prefixIconColor: colors.onSurfaceVariant,
        prefixIconConstraints: const BoxConstraints(
          minWidth: NoemaMetrics.touch,
        ),
        constraints: const BoxConstraints(minHeight: NoemaMetrics.touch),
      ),
      chipTheme: ChipThemeData(
        backgroundColor: colors.surfaceContainerLow,
        selectedColor: colors.secondaryContainer,
        checkmarkColor: colors.onSecondaryContainer,
        labelStyle: text.labelLarge,
        secondaryLabelStyle: text.labelLarge?.copyWith(
          color: colors.onSecondaryContainer,
        ),
        side: BorderSide(color: colors.outline),
        shape: pill,
        padding: const EdgeInsets.symmetric(
          horizontal: NoemaSpacing.sm,
          vertical: NoemaSpacing.xs,
        ),
      ),
      dividerTheme: DividerThemeData(
        thickness: 1,
        space: 1,
        color: colors.outlineVariant.withValues(alpha: .3),
      ),
      progressIndicatorTheme: ProgressIndicatorThemeData(
        color: colors.primary,
        linearTrackColor: colors.surfaceContainerHighest,
        linearMinHeight: NoemaSpacing.xs,
      ),
    );
  }

  static WidgetStateProperty<Color> _foreground(
    ColorScheme colors,
    Color active,
  ) => WidgetStateProperty.resolveWith(
    (states) => states.contains(WidgetState.disabled)
        ? colors.onSurfaceVariant
        : active,
  );

  static WidgetStateProperty<Color?> _overlay(
    Color ink,
  ) => WidgetStateProperty.resolveWith((states) {
    if (states.contains(WidgetState.pressed)) return ink.withValues(alpha: .15);
    if (states.contains(WidgetState.focused)) return ink.withValues(alpha: .12);
    if (states.contains(WidgetState.hovered)) return ink.withValues(alpha: .08);
    return null;
  });

  static WidgetStateProperty<BorderSide> _buttonBorder(
    ColorScheme colors,
    Color? base,
  ) => WidgetStateProperty.resolveWith((states) {
    if (states.contains(WidgetState.focused)) {
      return BorderSide(color: colors.secondary, width: 2);
    }
    return base == null ? BorderSide.none : BorderSide(color: base);
  });
}
