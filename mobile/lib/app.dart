import 'package:material_ui/material_ui.dart';

import 'core/theme/noema_theme.dart';
import 'core/theme/noema_tokens.dart';
import 'features/splash/noema_start_screen.dart';

class NoemaApp extends StatelessWidget {
  const NoemaApp({
    this.themeMode = ThemeMode.dark,
    this.home = const NoemaStartScreen(),
    this.builder,
    super.key,
  });

  final ThemeMode themeMode;
  final Widget home;
  final TransitionBuilder? builder;

  @override
  Widget build(BuildContext context) => MaterialApp(
    title: 'Noema',
    debugShowCheckedModeBanner: false,
    locale: const Locale('fr'),
    supportedLocales: const [Locale('fr')],
    localizationsDelegates: GlobalMaterialLocalizations.delegates,
    themeMode: themeMode,
    darkTheme: NoemaTheme.dark,
    theme: NoemaTheme.light,
    themeAnimationDuration: NoemaMotion.resolve(
      context,
      NoemaMotion.stateChange,
    ),
    home: home,
    builder: builder,
  );
}
