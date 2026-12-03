import 'package:flutter_test/flutter_test.dart';
import 'package:integration_test/integration_test.dart';
import 'package:material_ui/material_ui.dart';
import 'package:noema/dev/component_gallery.dart';

void main() {
  IntegrationTestWidgetsFlutterBinding.ensureInitialized();

  testWidgets('Android gallery supports theme, large text and bundled images', (
    tester,
  ) async {
    await tester.pumpWidget(const NoemaComponentGallery());
    await tester.pump(const Duration(milliseconds: 300));
    final title = find.text('Composants Noema');
    expect(Theme.of(tester.element(title)).brightness, Brightness.dark);
    await tester.tap(find.byTooltip('Passer au thème Ivoire'));
    await tester.pump();
    await tester.pump(const Duration(milliseconds: 300));
    expect(Theme.of(tester.element(title)).brightness, Brightness.light);
    await tester.tap(find.text('2×'));
    await tester.pump();
    expect(MediaQuery.textScalerOf(tester.element(title)).scale(12), 24);
    await tester.ensureVisible(find.text('Libellés longs'));
    await tester.tap(find.text('Libellés longs'));
    await tester.pump();
    final scroll = find.byKey(const ValueKey('gallery-scroll'));
    final start = find.text('Réflexion à la une');
    await tester.scrollUntilVisible(
      start,
      180,
      scrollable: find
          .descendant(of: scroll, matching: find.byType(Scrollable))
          .first,
    );
    await tester.pump(const Duration(milliseconds: 300));
    expect(find.text(galleryLongTitle), findsWidgets);
    expect(tester.takeException(), isNull);
  });
}
