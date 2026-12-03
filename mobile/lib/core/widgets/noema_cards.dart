import 'package:material_ui/material_ui.dart';
import 'package:material_symbols_icons/symbols.dart';

import '../theme/noema_tokens.dart';
import '../theme/noema_typography.dart';
import 'noema_buttons.dart';

class EpisodeListCard extends StatelessWidget {
  const EpisodeListCard({
    required this.title,
    required this.themeLabel,
    required this.durationLabel,
    required this.summary,
    this.cover,
    this.coverAlt,
    this.onOpen,
    super.key,
  });

  final String title;
  final String themeLabel;
  final String durationLabel;
  final String summary;
  final ImageProvider<Object>? cover;
  final String? coverAlt;
  final VoidCallback? onOpen;

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    final colors = theme.colorScheme;
    return _CardSurface(
      onTap: onOpen,
      child: Padding(
        padding: const EdgeInsets.all(NoemaSpacing.sm),
        child: Row(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            SizedBox.square(
              dimension: NoemaMetrics.cardCover,
              child: _Cover(
                image: cover,
                alt: coverAlt,
                radius: NoemaRadii.standard,
              ),
            ),
            const SizedBox(width: NoemaSpacing.md),
            Expanded(
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Wrap(
                    spacing: NoemaSpacing.sm,
                    runSpacing: NoemaSpacing.xs,
                    crossAxisAlignment: WrapCrossAlignment.center,
                    children: [
                      Text(
                        themeLabel,
                        style: theme.textTheme.labelSmall?.copyWith(
                          color: colors.secondary,
                        ),
                      ),
                      Text(
                        durationLabel,
                        style: NoemaTypography.of(context).monoSm
                            .copyWith(color: colors.onSurfaceVariant),
                      ),
                    ],
                  ),
                  const SizedBox(height: NoemaSpacing.xs),
                  Text(title, style: theme.textTheme.titleMedium),
                  const SizedBox(height: NoemaSpacing.xs),
                  Text(
                    summary,
                    style: theme.textTheme.bodyMedium?.copyWith(
                      color: colors.onSurfaceVariant,
                    ),
                  ),
                ],
              ),
            ),
          ],
        ),
      ),
    );
  }
}

class FeaturedEpisodeCard extends StatelessWidget {
  const FeaturedEpisodeCard({
    required this.title,
    required this.episodeLabel,
    required this.summary,
    required this.onListen,
    this.onNotes,
    this.cover,
    this.coverAlt,
    super.key,
  });

  final String title;
  final String episodeLabel;
  final String summary;
  final VoidCallback? onListen;
  final VoidCallback? onNotes;
  final ImageProvider<Object>? cover;
  final String? coverAlt;

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    final colors = theme.colorScheme;
    final type = NoemaTypography.of(context);
    final wide =
        MediaQuery.sizeOf(context).width >= NoemaMetrics.wideBreakpoint;
    return Card(
      clipBehavior: Clip.antiAlias,
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.stretch,
        children: [
          SizedBox(
            height: NoemaMetrics.featuredCoverHeight,
            child: _Cover(image: cover, alt: coverAlt, radius: 0),
          ),
          Padding(
            padding: const EdgeInsets.all(NoemaSpacing.lg),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Wrap(
                  spacing: NoemaSpacing.md,
                  runSpacing: NoemaSpacing.xs,
                  children: [
                    Text(
                      'Réflexion à la une',
                      style: theme.textTheme.labelSmall?.copyWith(
                        color: colors.secondary,
                      ),
                    ),
                    Text(
                      episodeLabel,
                      style: type.monoSm.copyWith(
                        color: colors.onSurfaceVariant,
                      ),
                    ),
                  ],
                ),
                const SizedBox(height: NoemaSpacing.sm),
                Semantics(
                  header: true,
                  child: Text(
                    title,
                    style: wide
                        ? theme.textTheme.displayLarge
                        : type.displayLgMobile.copyWith(
                            color: colors.onSurface,
                          ),
                  ),
                ),
                const SizedBox(height: NoemaSpacing.sm),
                Text(
                  summary,
                  style: theme.textTheme.bodyMedium?.copyWith(
                    color: colors.onSurfaceVariant,
                  ),
                ),
                const SizedBox(height: NoemaSpacing.md),
                Wrap(
                  spacing: NoemaSpacing.sm,
                  runSpacing: NoemaSpacing.sm,
                  children: [
                    NoemaPrimaryButton(
                      label: 'Écouter l’épisode',
                      icon: Symbols.play_arrow,
                      onPressed: onListen,
                    ),
                    if (onNotes != null)
                      NoemaSecondaryButton(label: 'Notes', onPressed: onNotes),
                  ],
                ),
              ],
            ),
          ),
        ],
      ),
    );
  }
}

class ThemeCategoryCard extends StatelessWidget {
  const ThemeCategoryCard({
    required this.title,
    required this.description,
    required this.episodeCount,
    this.onOpen,
    super.key,
  }) : assert(episodeCount >= 0);

  final String title;
  final String description;
  final int episodeCount;
  final VoidCallback? onOpen;

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    final colors = theme.colorScheme;
    final unit = episodeCount == 1 ? 'épisode' : 'épisodes';
    return _CardSurface(
      onTap: onOpen,
      child: Padding(
        padding: const EdgeInsets.all(NoemaSpacing.lg),
        child: Row(
          children: [
            Expanded(
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Text(
                    '$episodeCount $unit',
                    style: NoemaTypography.of(context).monoSm
                        .copyWith(color: colors.secondary),
                  ),
                  const SizedBox(height: NoemaSpacing.sm),
                  Text(title, style: theme.textTheme.headlineMedium),
                  const SizedBox(height: NoemaSpacing.xs),
                  Text(
                    description,
                    style: theme.textTheme.bodyMedium?.copyWith(
                      color: colors.onSurfaceVariant,
                    ),
                  ),
                ],
              ),
            ),
            if (onOpen != null) ...[
              const SizedBox(width: NoemaSpacing.md),
              Icon(
                Symbols.arrow_forward,
                size: NoemaMetrics.actionIcon,
                color: colors.onSurfaceVariant,
              ),
            ],
          ],
        ),
      ),
    );
  }
}

class _Cover extends StatelessWidget {
  const _Cover({required this.image, required this.alt, required this.radius});
  final ImageProvider<Object>? image;
  final String? alt;
  final double radius;

  @override
  Widget build(BuildContext context) {
    const fallback = 'assets/images/cover_fallback.png';
    final source = image;
    return ClipRRect(
      borderRadius: BorderRadius.circular(radius),
      child: source == null
          ? Image.asset(fallback, fit: BoxFit.cover, excludeFromSemantics: true)
          : Image(
              image: source,
              fit: BoxFit.cover,
              semanticLabel: alt,
              excludeFromSemantics: alt == null,
              errorBuilder: (context, error, stack) => Image.asset(
                fallback,
                fit: BoxFit.cover,
                excludeFromSemantics: true,
              ),
            ),
    );
  }
}

class _CardSurface extends StatelessWidget {
  const _CardSurface({required this.child, required this.onTap});
  final Widget child;
  final VoidCallback? onTap;

  @override
  Widget build(BuildContext context) => Card(
    clipBehavior: Clip.antiAlias,
    child: onTap == null
        ? child
        : MergeSemantics(
            child: Semantics(
              button: true,
              child: InkWell(onTap: onTap, child: child),
            ),
          ),
  );
}
