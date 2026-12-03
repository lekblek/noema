import 'package:material_ui/material_ui.dart';
import 'package:material_symbols_icons/symbols.dart';

import '../theme/noema_tokens.dart';
import 'noema_buttons.dart';

class NoemaSearchBar extends StatelessWidget {
  const NoemaSearchBar({
    required this.controller,
    this.onChanged,
    this.onSubmitted,
    this.autofocus = false,
    this.enabled = true,
    super.key,
  });

  final TextEditingController controller;
  final ValueChanged<String>? onChanged;
  final ValueChanged<String>? onSubmitted;
  final bool autofocus;
  final bool enabled;

  static const _label = 'Rechercher une réflexion';

  @override
  Widget build(BuildContext context) =>
      ValueListenableBuilder<TextEditingValue>(
        valueListenable: controller,
        builder: (context, value, child) => Semantics(
          label: value.text.isEmpty ? null : _label,
          child: TextField(
            controller: controller,
            enabled: enabled,
            autofocus: autofocus,
            textInputAction: TextInputAction.search,
            style: Theme.of(context).textTheme.bodyMedium,
            onChanged: onChanged,
            onSubmitted: onSubmitted,
            decoration: InputDecoration(
              labelText: _label,
              floatingLabelBehavior: FloatingLabelBehavior.never,
              prefixIcon: child,
              suffixIcon: enabled && value.text.isNotEmpty
                  ? NoemaIconButton(
                      icon: Symbols.close,
                      label: 'Effacer la recherche',
                      onPressed: () {
                        controller.clear();
                        onChanged?.call('');
                      },
                    )
                  : null,
              suffixIconConstraints: const BoxConstraints(
                minHeight: NoemaMetrics.touch,
                minWidth: NoemaMetrics.touch,
              ),
              contentPadding: const EdgeInsets.fromLTRB(
                0,
                NoemaSpacing.md,
                NoemaSpacing.sm,
                NoemaSpacing.md,
              ),
            ),
          ),
        ),
        child: const Icon(Symbols.search, size: NoemaMetrics.actionIcon),
      );
}
