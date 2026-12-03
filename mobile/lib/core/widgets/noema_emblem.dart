import 'dart:math' as math;

import 'package:material_ui/material_ui.dart';

class NoemaEmblem extends StatelessWidget {
  const NoemaEmblem({this.size = 96, this.semanticLabel, super.key});

  final double size;
  final String? semanticLabel;

  @override
  Widget build(BuildContext context) {
    final colors = Theme.of(context).colorScheme;
    final mark = DecoratedBox(
      decoration: BoxDecoration(
        color: colors.primaryContainer,
        shape: BoxShape.circle,
        border: Border.all(color: colors.secondary.withValues(alpha: .3)),
      ),
      child: SizedBox.square(
        dimension: size,
        child: Center(
          child: CustomPaint(
            size: Size.square(size / 2),
            painter: NoemaEmblemPainter(colors.onPrimaryContainer),
          ),
        ),
      ),
    );
    return semanticLabel == null
        ? mark
        : Semantics(label: semanticLabel, image: true, child: mark);
  }
}

class NoemaEmblemPainter extends CustomPainter {
  const NoemaEmblemPainter(this.color);

  final Color color;

  @override
  void paint(Canvas canvas, Size size) {
    final unit = math.min(size.width, size.height) / 64;
    final center = size.center(Offset.zero);
    final stroke = Paint()
      ..style = PaintingStyle.stroke
      ..strokeWidth = 1.25 * unit
      ..color = color;

    canvas.drawCircle(center, 22 * unit, stroke);
    final inner = Rect.fromCircle(center: center, radius: 11 * unit);
    for (var angle = 0.0; angle < 2 * math.pi; angle += 5 / 11) {
      canvas.drawArc(
        inner,
        angle,
        math.min(2 / 11, 2 * math.pi - angle),
        false,
        stroke,
      );
    }
    stroke.color = color.withValues(alpha: .5);
    canvas.drawLine(
      center - Offset(0, 28 * unit),
      center + Offset(0, 28 * unit),
      stroke,
    );
  }

  @override
  bool shouldRepaint(covariant NoemaEmblemPainter oldDelegate) =>
      oldDelegate.color != color;
}
