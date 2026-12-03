import 'package:flutter_test/flutter_test.dart';
import 'package:material_ui/material_ui.dart';

import 'fixture_support.dart';

void main() {
  TestWidgetsFlutterBinding.ensureInitialized();
  setUpAll(loadNoemaFonts);
  final seed = TextEditingController();
  final names = components(seed).keys.toList();
  seed.dispose();

  for (final mode in [ThemeMode.dark, ThemeMode.light]) {
    for (final name in names) {
      testWidgets('${mode.name} $name golden with bundled fonts', (
        tester,
      ) async {
        final search = TextEditingController(text: 'Mémoire et oubli');
        final size = mode == ThemeMode.dark
            ? const Size(390, 844)
            : const Size(412, 915);
        await mount(tester, components(search)[name]!, mode: mode, size: size);
        expect(tester.takeException(), isNull);
        await expectLater(
          find.byKey(captureKey),
          matchesGoldenFile('goldens/${mode.name}_$name.png'),
        );
        await tester.pumpWidget(const SizedBox());
        search.dispose();
      });
    }
  }
}
