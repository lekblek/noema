import 'package:material_ui/material_ui.dart';

import '../theme/noema_tokens.dart';

class NoemaPrimaryButton extends StatelessWidget {
  const NoemaPrimaryButton({
    required this.label,
    required this.onPressed,
    this.icon,
    super.key,
  });
  final String label;
  final VoidCallback? onPressed;
  final IconData? icon;

  @override
  Widget build(BuildContext context) => FilledButton(
    onPressed: onPressed,
    style: _motion(context),
    child: _ButtonLabel(label, icon),
  );
}

class NoemaSecondaryButton extends StatelessWidget {
  const NoemaSecondaryButton({
    required this.label,
    required this.onPressed,
    this.icon,
    super.key,
  });
  final String label;
  final VoidCallback? onPressed;
  final IconData? icon;

  @override
  Widget build(BuildContext context) => OutlinedButton(
    onPressed: onPressed,
    style: _motion(context),
    child: _ButtonLabel(label, icon),
  );
}

class NoemaIconButton extends StatelessWidget {
  const NoemaIconButton({
    required this.icon,
    required this.label,
    required this.onPressed,
    super.key,
  });
  final IconData icon;
  final String label;
  final VoidCallback? onPressed;

  @override
  Widget build(BuildContext context) => IconButton(
    tooltip: label,
    onPressed: onPressed,
    style: _motion(context),
    icon: Icon(icon, size: NoemaMetrics.actionIcon),
  );
}

ButtonStyle _motion(BuildContext context) => ButtonStyle(
  animationDuration: NoemaMotion.resolve(context, NoemaMotion.stateChange),
);

class _ButtonLabel extends StatelessWidget {
  const _ButtonLabel(this.label, this.icon);
  final String label;
  final IconData? icon;

  @override
  Widget build(BuildContext context) {
    final text = Text(label, textAlign: TextAlign.center);
    return icon == null
        ? text
        : Row(
            mainAxisSize: MainAxisSize.min,
            mainAxisAlignment: MainAxisAlignment.center,
            children: [
              Icon(icon, size: NoemaMetrics.inlineIcon),
              const SizedBox(width: NoemaSpacing.sm),
              Flexible(child: text),
            ],
          );
  }
}
