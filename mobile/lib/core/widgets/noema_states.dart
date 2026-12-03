import 'package:material_ui/material_ui.dart';
import 'package:material_symbols_icons/symbols.dart';

import '../theme/noema_tokens.dart';
import '../theme/noema_typography.dart';
import 'noema_buttons.dart';

class NoemaSkeletonCard extends StatefulWidget {
  const NoemaSkeletonCard({this.animate = true, super.key});
  final bool animate;

  @override
  State<NoemaSkeletonCard> createState() => _NoemaSkeletonCardState();
}

class _NoemaSkeletonCardState extends State<NoemaSkeletonCard>
    with SingleTickerProviderStateMixin {
  late final AnimationController _pulse = AnimationController(
    vsync: this,
    duration: NoemaMotion.skeletonPulse,
    value: 1,
  );

  @override
  void didChangeDependencies() {
    super.didChangeDependencies();
    _updateMotion();
  }

  @override
  void didUpdateWidget(covariant NoemaSkeletonCard oldWidget) {
    super.didUpdateWidget(oldWidget);
    _updateMotion();
  }

  void _updateMotion() {
    if (widget.animate && !MediaQuery.disableAnimationsOf(context)) {
      if (!_pulse.isAnimating) _pulse.repeat(reverse: true);
    } else {
      _pulse.stop();
      _pulse.value = 1;
    }
  }

  @override
  void dispose() {
    _pulse.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    return Card(
      child: Padding(
        padding: const EdgeInsets.all(NoemaSpacing.md),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Semantics(
              liveRegion: true,
              child: Text(
                'Chargement…',
                style: theme.textTheme.labelLarge?.copyWith(
                  color: theme.colorScheme.onSurfaceVariant,
                ),
              ),
            ),
            const SizedBox(height: NoemaSpacing.sm),
            FadeTransition(
              opacity: _pulse.drive(Tween<double>(begin: .4, end: .85)),
              child: const ExcludeSemantics(
                child: Row(
                  children: [
                    _SkeletonBlock(
                      NoemaMetrics.cardCover,
                      width: NoemaMetrics.cardCover,
                    ),
                    SizedBox(width: NoemaSpacing.md),
                    Expanded(
                      child: Column(
                        crossAxisAlignment: CrossAxisAlignment.start,
                        children: [
                          FractionallySizedBox(
                            widthFactor: .6,
                            alignment: Alignment.centerLeft,
                            child: _SkeletonBlock(NoemaSpacing.sm),
                          ),
                          SizedBox(height: NoemaSpacing.sm),
                          _SkeletonBlock(NoemaSpacing.md),
                          SizedBox(height: NoemaSpacing.sm),
                          FractionallySizedBox(
                            widthFactor: .8,
                            alignment: Alignment.centerLeft,
                            child: _SkeletonBlock(NoemaSpacing.sm),
                          ),
                        ],
                      ),
                    ),
                  ],
                ),
              ),
            ),
          ],
        ),
      ),
    );
  }
}

class _SkeletonBlock extends StatelessWidget {
  const _SkeletonBlock(this.height, {this.width = double.infinity});
  final double height;
  final double width;

  @override
  Widget build(BuildContext context) => Container(
    height: height,
    width: width,
    decoration: BoxDecoration(
      color: Theme.of(context).colorScheme.surfaceContainerHigh,
      borderRadius: BorderRadius.circular(NoemaRadii.standard),
    ),
  );
}

class NoemaEmptyState extends StatelessWidget {
  const NoemaEmptyState({
    this.title = 'Aucune réflexion trouvée',
    this.description = 'Essayez une autre recherche ou explorez les thèmes.',
    this.actionLabel = 'Explorer les thèmes',
    this.onExplore,
    super.key,
  });

  final String title;
  final String description;
  final String actionLabel;
  final VoidCallback? onExplore;

  @override
  Widget build(BuildContext context) {
    final colors = Theme.of(context).colorScheme;
    return _StatePanel(
      icon: Symbols.search_off,
      iconBackground: colors.surfaceContainerHigh,
      iconForeground: colors.onSurface,
      title: title,
      description: description,
      actions: [
        if (onExplore != null)
          NoemaSecondaryButton(label: actionLabel, onPressed: onExplore),
      ],
    );
  }
}

class NoemaErrorState extends StatelessWidget {
  const NoemaErrorState({
    this.title = 'Connexion interrompue',
    this.description = 'Le catalogue est momentanément inaccessible.',
    required this.onRetry,
    this.showOfflineAction = false,
    this.onOffline,
    super.key,
  });

  final String title;
  final String description;
  final VoidCallback? onRetry;
  final bool showOfflineAction;
  final VoidCallback? onOffline;

  @override
  Widget build(BuildContext context) {
    final colors = Theme.of(context).colorScheme;
    return _StatePanel(
      icon: Symbols.cloud_off,
      iconBackground: colors.errorContainer,
      iconForeground: colors.onErrorContainer,
      title: title,
      description: description,
      actions: [
        NoemaPrimaryButton(label: 'Réessayer la connexion', onPressed: onRetry),
        if (showOfflineAction)
          NoemaSecondaryButton(
            label: 'Consulter le catalogue hors ligne',
            onPressed: onOffline,
          ),
      ],
    );
  }
}

class _StatePanel extends StatelessWidget {
  const _StatePanel({
    required this.icon,
    required this.iconBackground,
    required this.iconForeground,
    required this.title,
    required this.description,
    required this.actions,
  });

  final IconData icon;
  final Color iconBackground;
  final Color iconForeground;
  final String title;
  final String description;
  final List<Widget> actions;

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    final colors = theme.colorScheme;
    return Padding(
      padding: const EdgeInsets.symmetric(vertical: NoemaSpacing.lg),
      child: Column(
        children: [
          SizedBox.square(
            dimension: NoemaMetrics.cardCover,
            child: DecoratedBox(
              decoration: BoxDecoration(
                shape: BoxShape.circle,
                color: iconBackground,
              ),
              child: Icon(
                icon,
                color: iconForeground,
                size: NoemaMetrics.actionIcon,
              ),
            ),
          ),
          const SizedBox(height: NoemaSpacing.md),
          Semantics(
            liveRegion: true,
            child: Column(
              children: [
                Semantics(
                  header: true,
                  child: Text(
                    title,
                    textAlign: TextAlign.center,
                    style: NoemaTypography.of(context).headlineLgMobile
                        .copyWith(color: colors.onSurface),
                  ),
                ),
                const SizedBox(height: NoemaSpacing.sm),
                Text(
                  description,
                  textAlign: TextAlign.center,
                  style: theme.textTheme.bodyMedium?.copyWith(
                    color: colors.onSurfaceVariant,
                  ),
                ),
              ],
            ),
          ),
          if (actions.isNotEmpty) ...[
            const SizedBox(height: NoemaSpacing.md),
            Wrap(
              spacing: NoemaSpacing.sm,
              runSpacing: NoemaSpacing.sm,
              alignment: WrapAlignment.center,
              children: actions,
            ),
          ],
        ],
      ),
    );
  }
}
