import 'package:material_ui/material_ui.dart';

import '../theme/noema_tokens.dart';

class EditorialQuoteBlock extends StatelessWidget {
  const EditorialQuoteBlock({
    required this.quote,
    required this.attribution,
    super.key,
  });
  final String quote;
  final String attribution;

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    final colors = theme.colorScheme;
    final rule = BorderSide(color: colors.outlineVariant.withValues(alpha: .3));
    return DecoratedBox(
      decoration: BoxDecoration(
        border: Border(top: rule, bottom: rule),
      ),
      child: Padding(
        padding: const EdgeInsets.symmetric(
          vertical: NoemaSpacing.lg,
          horizontal: NoemaSpacing.md,
        ),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            Text(
              '« $quote »',
              textAlign: TextAlign.center,
              style: theme.textTheme.headlineMedium?.copyWith(
                fontStyle: FontStyle.italic,
              ),
            ),
            const SizedBox(height: NoemaSpacing.md),
            Text(
              attribution,
              textAlign: TextAlign.center,
              style: theme.textTheme.labelSmall?.copyWith(
                color: colors.secondary,
              ),
            ),
          ],
        ),
      ),
    );
  }
}
