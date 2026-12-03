import 'package:material_ui/material_ui.dart';

import '../../core/theme/noema_tokens.dart';
import '../../core/theme/noema_typography.dart';
import '../../core/widgets/noema_emblem.dart';

class NoemaStartScreen extends StatelessWidget {
  const NoemaStartScreen({super.key});

  @override
  Widget build(BuildContext context) {
    final colors = Theme.of(context).colorScheme;
    return Scaffold(
      body: SafeArea(
        child: Center(
          child: SingleChildScrollView(
            padding: const EdgeInsets.all(NoemaSpacing.pageMargin),
            child: Column(
              mainAxisSize: MainAxisSize.min,
              children: [
                const NoemaEmblem(),
                const SizedBox(height: NoemaSpacing.xl),
                Semantics(
                  header: true,
                  child: Text(
                    'Noema',
                    textAlign: TextAlign.center,
                    style: NoemaTypography.of(context).displayLgMobile
                        .copyWith(color: colors.onSurface),
                  ),
                ),
                const SizedBox(height: NoemaSpacing.md),
                Text(
                  'Écouter. Penser. Questionner.',
                  textAlign: TextAlign.center,
                  style: Theme.of(context).textTheme.headlineMedium?.copyWith(
                    color: colors.secondary,
                    fontStyle: FontStyle.italic,
                  ),
                ),
              ],
            ),
          ),
        ),
      ),
    );
  }
}
