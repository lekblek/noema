import 'package:material_ui/material_ui.dart';
import 'package:material_symbols_icons/symbols.dart';

import '../app.dart';
import '../core/theme/noema_tokens.dart';
import '../core/widgets/editorial_quote_block.dart';
import '../core/widgets/noema_app_bar.dart';
import '../core/widgets/noema_buttons.dart';
import '../core/widgets/noema_cards.dart';
import '../core/widgets/noema_emblem.dart';
import '../core/widgets/noema_search_bar.dart';
import '../core/widgets/noema_states.dart';

/// Purely synthetic fixtures shared by the gallery and visual checks.
const galleryTitle = 'Habiter le temps présent';
const galleryLongTitle =
    'Habiter le temps présent lorsque nos certitudes vacillent';
const gallerySummary =
    'Une réflexion sur l’attention, la mémoire et le temps qui nous traverse.';
const galleryQuote =
    'L’attention donne au présent une profondeur que la hâte lui retire.';

class NoemaComponentGallery extends StatefulWidget {
  const NoemaComponentGallery({super.key});

  @override
  State<NoemaComponentGallery> createState() => _NoemaComponentGalleryState();
}

class _NoemaComponentGalleryState extends State<NoemaComponentGallery> {
  ThemeMode _mode = ThemeMode.dark;
  double _scale = 1;
  bool _long = false;
  bool _reduced = false;

  @override
  Widget build(BuildContext context) => NoemaApp(
    themeMode: _mode,
    builder: (context, child) {
      final media = MediaQuery.of(context);
      return MediaQuery(
        data: media.copyWith(
          textScaler: TextScaler.linear(_scale),
          disableAnimations: media.disableAnimations || _reduced,
        ),
        child: child!,
      );
    },
    home: _GalleryPage(
      mode: _mode,
      scale: _scale,
      longLabels: _long,
      reduced: _reduced,
      onMode: (value) => setState(() => _mode = value),
      onScale: (value) => setState(() => _scale = value),
      onLongLabels: (value) => setState(() => _long = value),
      onReduced: (value) => setState(() => _reduced = value),
    ),
  );
}

class _GalleryPage extends StatefulWidget {
  const _GalleryPage({
    required this.mode,
    required this.scale,
    required this.longLabels,
    required this.reduced,
    required this.onMode,
    required this.onScale,
    required this.onLongLabels,
    required this.onReduced,
  });

  final ThemeMode mode;
  final double scale;
  final bool longLabels;
  final bool reduced;
  final ValueChanged<ThemeMode> onMode;
  final ValueChanged<double> onScale;
  final ValueChanged<bool> onLongLabels;
  final ValueChanged<bool> onReduced;

  @override
  State<_GalleryPage> createState() => _GalleryPageState();
}

class _GalleryPageState extends State<_GalleryPage> {
  final _search = TextEditingController(text: 'Mémoire');

  @override
  void dispose() {
    _search.dispose();
    super.dispose();
  }

  void _preview() {
    ScaffoldMessenger.of(context)
      ..hideCurrentSnackBar()
      ..showSnackBar(const SnackBar(content: Text('Action de démonstration')));
  }

  @override
  Widget build(BuildContext context) {
    final text = Theme.of(context).textTheme;
    final title = widget.longLabels ? galleryLongTitle : galleryTitle;
    return Scaffold(
      body: SafeArea(
        child: Center(
          child: ConstrainedBox(
            constraints: const BoxConstraints(
              maxWidth:
                  NoemaMetrics.editorialWidth + 2 * NoemaSpacing.pageMargin,
            ),
            child: ListView(
              key: const ValueKey('gallery-scroll'),
              padding: const EdgeInsets.symmetric(
                horizontal: NoemaSpacing.pageMargin,
                vertical: NoemaSpacing.md,
              ),
              children: [
                NoemaAppBar(
                  title: 'Composants Noema',
                  subtitle: 'Galerie de développement',
                  actions: [
                    NoemaIconButton(
                      icon: widget.mode == ThemeMode.dark
                          ? Symbols.light_mode
                          : Symbols.dark_mode,
                      label: widget.mode == ThemeMode.dark
                          ? 'Passer au thème Ivoire'
                          : 'Passer au thème Obsidienne',
                      onPressed: () => widget.onMode(
                        widget.mode == ThemeMode.dark
                            ? ThemeMode.light
                            : ThemeMode.dark,
                      ),
                    ),
                  ],
                ),
                const SizedBox(height: NoemaSpacing.md),
                Text('Taille du texte', style: text.titleMedium),
                const SizedBox(height: NoemaSpacing.sm),
                Wrap(
                  spacing: NoemaSpacing.sm,
                  runSpacing: NoemaSpacing.sm,
                  children: [
                    for (final (scale, label) in const [
                      (1.0, '1×'),
                      (1.5, '1,5×'),
                      (2.0, '2×'),
                    ])
                      ChoiceChip(
                        label: Text(label),
                        selected: widget.scale == scale,
                        onSelected: (_) => widget.onScale(scale),
                      ),
                  ],
                ),
                SwitchListTile(
                  contentPadding: EdgeInsets.zero,
                  title: const Text('Libellés longs'),
                  value: widget.longLabels,
                  onChanged: widget.onLongLabels,
                ),
                SwitchListTile(
                  contentPadding: EdgeInsets.zero,
                  title: const Text('Mouvement réduit'),
                  value: widget.reduced,
                  onChanged: widget.onReduced,
                ),
                const SizedBox(height: NoemaSpacing.section),
                const Center(
                  child: NoemaEmblem(semanticLabel: 'Emblème de Noema'),
                ),
                const SizedBox(height: NoemaSpacing.lg),
                NoemaSearchBar(controller: _search),
                const SizedBox(height: NoemaSpacing.lg),
                FeaturedEpisodeCard(
                  title: title,
                  episodeLabel: 'Épisode 01 · 24 min',
                  summary: gallerySummary,
                  onListen: _preview,
                  onNotes: _preview,
                ),
                const SizedBox(height: NoemaSpacing.section),
                const EditorialQuoteBlock(
                  quote: galleryQuote,
                  attribution: 'Cahiers de Noema',
                ),
                const SizedBox(height: NoemaSpacing.section),
                Text('Catalogue', style: text.headlineSmall),
                const SizedBox(height: NoemaSpacing.md),
                EpisodeListCard(
                  title: title,
                  themeLabel: 'Existence & Liberté',
                  durationLabel: '24 min',
                  summary: gallerySummary,
                  onOpen: _preview,
                ),
                const SizedBox(height: NoemaSpacing.md),
                ThemeCategoryCard(
                  title: 'Conscience & Esprit',
                  description: 'Ce que l’expérience nous apprend de la pensée.',
                  episodeCount: 3,
                  onOpen: _preview,
                ),
                const SizedBox(height: NoemaSpacing.section),
                Wrap(
                  spacing: NoemaSpacing.sm,
                  runSpacing: NoemaSpacing.sm,
                  children: [
                    NoemaPrimaryButton(
                      label: widget.longLabels
                          ? 'Reprendre l’écoute de cette réflexion'
                          : 'Reprendre l’écoute',
                      icon: Symbols.play_arrow,
                      onPressed: _preview,
                    ),
                    const NoemaSecondaryButton(
                      label: 'Lecture indisponible',
                      onPressed: null,
                    ),
                    const NoemaIconButton(
                      icon: Symbols.play_disabled,
                      label: 'Audio indisponible',
                      onPressed: null,
                    ),
                  ],
                ),
                const SizedBox(height: NoemaSpacing.section),
                const NoemaSkeletonCard(),
                const SizedBox(height: NoemaSpacing.section),
                NoemaEmptyState(onExplore: _preview),
                NoemaErrorState(onRetry: _preview, showOfflineAction: true),
              ],
            ),
          ),
        ),
      ),
    );
  }
}
