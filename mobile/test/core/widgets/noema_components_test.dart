import 'package:flutter_test/flutter_test.dart';
import 'package:material_symbols_icons/symbols.dart';
import 'package:material_ui/material_ui.dart';
import 'package:noema/app.dart';
import 'package:noema/core/widgets/noema_buttons.dart';
import 'package:noema/core/widgets/noema_cards.dart';
import 'package:noema/core/widgets/noema_search_bar.dart';
import 'package:noema/core/widgets/noema_states.dart';
import 'package:noema/dev/component_gallery.dart';

import 'fixture_support.dart';

void main() {
  TestWidgetsFlutterBinding.ensureInitialized();
  setUpAll(loadNoemaFonts);
  final seed = TextEditingController();
  final names = components(seed).keys.toList();
  seed.dispose();

  for (final mode in [ThemeMode.dark, ThemeMode.light]) {
    for (final scale in [1.0, 1.5, 2.0]) {
      for (final name in names) {
        testWidgets('${mode.name} $name supports long labels at $scale×', (
          tester,
        ) async {
          final search = TextEditingController(
            text: 'La mémoire des expériences vécues',
          );
          final semantics = tester.ensureSemantics();
          final size = scale == 2 ? const Size(320, 860) : const Size(412, 915);
          await mount(
            tester,
            components(search, long: true)[name]!,
            mode: mode,
            size: size,
            scale: scale,
          );
          expect(tester.takeException(), isNull);
          await expectLater(tester, meetsGuideline(androidTapTargetGuideline));
          await expectLater(tester, meetsGuideline(labeledTapTargetGuideline));
          semantics.dispose();
          await tester.pumpWidget(const SizedBox());
          search.dispose();
        });
      }
    }
  }

  testWidgets('the app starts with the Obsidienne theme and French controls', (
    tester,
  ) async {
    await tester.pumpWidget(const NoemaApp());
    await tester.pump();
    final context = tester.element(find.text('Écouter. Penser. Questionner.'));
    expect(Theme.of(context).brightness, Brightness.dark);
    expect(Localizations.localeOf(context).languageCode, 'fr');
  });

  testWidgets('buttons expose labels and block disabled actions', (
    tester,
  ) async {
    var presses = 0;
    final semantics = tester.ensureSemantics();
    await mount(
      tester,
      Column(
        children: [
          NoemaPrimaryButton(label: 'Continuer', onPressed: () => presses++),
          const NoemaSecondaryButton(label: 'Indisponible', onPressed: null),
          NoemaIconButton(
            icon: Symbols.search,
            label: 'Rechercher',
            onPressed: () => presses++,
          ),
        ],
      ),
      mode: ThemeMode.dark,
      size: const Size(390, 844),
    );
    await tester.tap(find.text('Continuer'));
    await tester.tap(find.text('Indisponible'));
    await tester.tap(find.byTooltip('Rechercher'));
    expect(presses, 2);
    expect(tester.getSize(find.byTooltip('Rechercher')), const Size(48, 48));
    await expectLater(tester, meetsGuideline(labeledTapTargetGuideline));
    semantics.dispose();
  });

  testWidgets('search supports input, submission and clearing', (tester) async {
    final controller = TextEditingController();
    final semantics = tester.ensureSemantics();
    final changes = <String>[];
    var submitted = '';
    await mount(
      tester,
      NoemaSearchBar(
        controller: controller,
        onChanged: changes.add,
        onSubmitted: (value) => submitted = value,
      ),
      mode: ThemeMode.light,
      size: const Size(390, 844),
    );
    await tester.enterText(find.byType(TextField), 'Éthique');
    await tester.testTextInput.receiveAction(TextInputAction.search);
    expect(submitted, 'Éthique');
    await tester.pump();
    final field = tester
        .getSemantics(find.byType(TextField))
        .getSemanticsData();
    expect(field.label, contains('Rechercher une réflexion'));
    expect(field.value, 'Éthique');
    expect(
      tester.getSize(find.byTooltip('Effacer la recherche')),
      const Size(48, 48),
    );
    await tester.tap(find.byTooltip('Effacer la recherche'));
    await tester.pump();
    expect(changes, ['Éthique', '']);
    expect(controller.text, isEmpty);
    expect(find.byTooltip('Effacer la recherche'), findsNothing);
    semantics.dispose();
    await tester.pumpWidget(const SizedBox());
    controller.dispose();
  });

  testWidgets('cards and retry invoke their passed callbacks', (tester) async {
    final calls = <String>[];
    await mount(
      tester,
      Column(
        children: [
          const NoemaEmptyState(),
          EpisodeListCard(
            title: 'Épisode',
            themeLabel: 'Temps',
            durationLabel: '12 min',
            summary: 'Une réflexion.',
            onOpen: () => calls.add('fiche'),
          ),
          NoemaErrorState(
            onRetry: () => calls.add('réessai'),
            showOfflineAction: true,
          ),
        ],
      ),
      mode: ThemeMode.light,
      size: const Size(412, 915),
    );
    await tester.tap(find.text('Épisode'));
    await tester.tap(find.text('Réessayer la connexion'));
    await tester.tap(find.text('Consulter le catalogue hors ligne'));
    expect(calls, ['fiche', 'réessai']);
  });

  testWidgets('loading pulse is stationary with reduced motion', (
    tester,
  ) async {
    await mount(
      tester,
      const NoemaSkeletonCard(),
      mode: ThemeMode.dark,
      size: const Size(390, 844),
    );
    final pulse = find.descendant(
      of: find.byType(NoemaSkeletonCard),
      matching: find.byType(FadeTransition),
    );
    final before = tester.widget<FadeTransition>(pulse).opacity.value;
    await tester.pump(const Duration(milliseconds: 380));
    expect(tester.widget<FadeTransition>(pulse).opacity.value, before);
    expect(before, .85);
  });

  testWidgets(
    'gallery can change theme, simulate long text and reduce motion',
    (tester) async {
      await tester.pumpWidget(const NoemaComponentGallery());
      await tester.pump();
      await tester.tap(find.byTooltip('Passer au thème Ivoire'));
      await tester.pump();
      await tester.pump(const Duration(milliseconds: 250));
      expect(
        Theme.of(tester.element(find.text('Composants Noema'))).brightness,
        Brightness.light,
      );
      await tester.tap(find.text('1,5×'));
      await tester.pump();
      expect(
        MediaQuery.textScalerOf(tester.element(find.text('1,5×'))).scale(12),
        18,
      );
      await tester.tap(find.text('Mouvement réduit'));
      await tester.pump();
      expect(
        MediaQuery.disableAnimationsOf(
          tester.element(find.text('Mouvement réduit')),
        ),
        isTrue,
      );
    },
  );
}
