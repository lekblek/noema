import 'dart:convert';

import 'package:flutter/services.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:material_symbols_icons/symbols.dart';
import 'package:material_ui/material_ui.dart';
import 'package:noema/app.dart';
import 'package:noema/core/theme/noema_tokens.dart';
import 'package:noema/core/widgets/editorial_quote_block.dart';
import 'package:noema/core/widgets/noema_app_bar.dart';
import 'package:noema/core/widgets/noema_buttons.dart';
import 'package:noema/core/widgets/noema_cards.dart';
import 'package:noema/core/widgets/noema_emblem.dart';
import 'package:noema/core/widgets/noema_search_bar.dart';
import 'package:noema/core/widgets/noema_states.dart';
import 'package:noema/dev/component_gallery.dart';

const captureKey = ValueKey('capture');

void _action() {}

Map<String, Widget> components(
  TextEditingController search, {
  bool long = false,
}) {
  final title = long ? galleryLongTitle : galleryTitle;
  return {
    'emblem': const Center(
      child: NoemaEmblem(semanticLabel: 'Emblème de Noema'),
    ),
    'app_bar': NoemaAppBar(
      title: long ? 'Catalogue des réflexions philosophiques' : 'Noema',
      subtitle: 'Écouter. Penser. Questionner.',
      actions: [
        NoemaIconButton(
          icon: Symbols.search,
          label: 'Rechercher',
          onPressed: _action,
        ),
        NoemaIconButton(
          icon: Symbols.tune,
          label: 'Paramètres',
          onPressed: _action,
        ),
      ],
    ),
    'primary_button': Center(
      child: NoemaPrimaryButton(
        label: long
            ? 'Reprendre l’écoute de cette réflexion'
            : 'Reprendre l’écoute',
        icon: Symbols.play_arrow,
        onPressed: _action,
      ),
    ),
    'secondary_button': Center(
      child: NoemaSecondaryButton(
        label: long
            ? 'Consulter le catalogue hors ligne'
            : 'Explorer les thèmes',
        onPressed: _action,
      ),
    ),
    'icon_button': const Center(
      child: NoemaIconButton(
        icon: Symbols.search,
        label: 'Rechercher',
        onPressed: _action,
      ),
    ),
    'episode_list_card': EpisodeListCard(
      title: title,
      themeLabel: 'Existence & Liberté',
      durationLabel: '24 min',
      summary: gallerySummary,
      onOpen: _action,
    ),
    'featured_episode_card': FeaturedEpisodeCard(
      title: title,
      episodeLabel: 'Épisode 01 · 24 min',
      summary: gallerySummary,
      onListen: _action,
      onNotes: _action,
    ),
    'theme_category_card': ThemeCategoryCard(
      title: long
          ? 'Conscience, attention et expérience intérieure'
          : 'Conscience & Esprit',
      description: 'Ce que l’expérience nous apprend de la pensée.',
      episodeCount: 3,
      onOpen: _action,
    ),
    'editorial_quote': const EditorialQuoteBlock(
      quote: galleryQuote,
      attribution: 'Cahiers de Noema',
    ),
    'search_bar': NoemaSearchBar(controller: search),
    'skeleton_card': const NoemaSkeletonCard(animate: false),
    'empty_state': const NoemaEmptyState(onExplore: _action),
    'error_state': const NoemaErrorState(
      onRetry: _action,
      showOfflineAction: true,
    ),
  };
}

Future<void> loadNoemaFonts() async {
  final manifest = jsonDecode(
    await rootBundle.loadString('FontManifest.json'),
  ) as List<Object?>;
  for (final family in manifest.cast<Map<String, Object?>>()) {
    final name = family['family']! as String;
    if (!{
          'Playfair',
          'Poppins',
          'Source Code Pro',
          'MaterialIcons',
        }.contains(name) &&
        !name.startsWith('packages/material_symbols_icons/')) {
      continue;
    }
    final loader = FontLoader(name);
    for (final font
        in (family['fonts']! as List<Object?>).cast<Map<String, Object?>>()) {
      loader.addFont(rootBundle.load(font['asset']! as String));
    }
    await loader.load();
  }
}

Future<void> mount(
  WidgetTester tester,
  Widget component, {
  required ThemeMode mode,
  required Size size,
  double scale = 1,
  bool reduced = true,
}) async {
  tester.view.devicePixelRatio = 1;
  tester.view.physicalSize = size;
  addTearDown(tester.view.resetPhysicalSize);
  addTearDown(tester.view.resetDevicePixelRatio);
  await tester.pumpWidget(
    NoemaApp(
      themeMode: mode,
      builder: (context, child) => MediaQuery(
        data: MediaQuery.of(context).copyWith(
          textScaler: TextScaler.linear(scale),
          disableAnimations: reduced,
        ),
        child: child!,
      ),
      home: Scaffold(
        body: RepaintBoundary(
          key: captureKey,
          child: Builder(
            builder: (context) => ColoredBox(
              color: Theme.of(context).scaffoldBackgroundColor,
              child: SingleChildScrollView(
                padding: const EdgeInsets.all(NoemaSpacing.pageMargin),
                child: SizedBox(width: double.infinity, child: component),
              ),
            ),
          ),
        ),
      ),
    ),
  );
  await tester.runAsync(() async {
    final context = tester.element(find.byKey(captureKey));
    await precacheImage(
      const AssetImage('assets/images/cover_fallback.png'),
      context,
    );
  });
  await tester.pump();
}
