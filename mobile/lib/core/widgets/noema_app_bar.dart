import 'dart:math' as math;

import 'package:material_ui/material_ui.dart';
import 'package:material_symbols_icons/symbols.dart';

import '../theme/noema_tokens.dart';
import 'noema_buttons.dart';

/// A header that grows with its text. Place it inside the page's SafeArea.
class NoemaAppBar extends StatelessWidget {
  const NoemaAppBar({
    this.title = 'Noema',
    this.subtitle,
    this.onBack,
    this.actions = const <NoemaIconButton>[],
    super.key,
  });

  final String title;
  final String? subtitle;
  final VoidCallback? onBack;
  final List<NoemaIconButton> actions;

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    return Padding(
      padding: const EdgeInsets.symmetric(vertical: NoemaSpacing.sm),
      child: LayoutBuilder(
        builder: (context, constraints) => Row(
          children: [
            if (onBack != null) ...[
              NoemaIconButton(
                icon: Symbols.arrow_back,
                label: 'Retour',
                onPressed: onBack,
              ),
              const SizedBox(width: NoemaSpacing.sm),
            ],
            Expanded(
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Semantics(
                    header: true,
                    child: Text(title, style: theme.textTheme.headlineMedium),
                  ),
                  if (subtitle case final subtitle?)
                    Text(
                      subtitle,
                      style: theme.textTheme.labelSmall?.copyWith(
                        color: theme.colorScheme.secondary,
                      ),
                    ),
                ],
              ),
            ),
            if (actions.isNotEmpty) ...[
              const SizedBox(width: NoemaSpacing.xs),
              SizedBox(
                width: math.min(
                  actions.length * NoemaMetrics.touch,
                  constraints.maxWidth * .4,
                ),
                child: Align(
                  alignment: Alignment.centerRight,
                  child: Wrap(children: actions),
                ),
              ),
            ],
          ],
        ),
      ),
    );
  }
}
