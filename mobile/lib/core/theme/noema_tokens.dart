import 'package:material_ui/material_ui.dart';

abstract final class NoemaSpacing {
  static const double xs = 4;
  static const double sm = 8;
  static const double md = 16;
  static const double lg = 24;
  static const double xl = 32;
  static const double section = 40;
  static const double pageMargin = lg;
}

abstract final class NoemaRadii {
  static const double sm = 4;
  static const double standard = 8;
  static const double md = 12;
  static const double lg = 16;
  static const double xl = 24;
  static const double full = 9999;
}

abstract final class NoemaMetrics {
  static const double touch = 48;
  static const double inlineIcon = 20;
  static const double actionIcon = 24;
  static const double cardCover = 64;
  static const double featuredCoverHeight = 192;
  static const double wideBreakpoint = 600;
  static const double editorialWidth = 560;
}

abstract final class NoemaMotion {
  static const stateChange = Duration(milliseconds: 150);
  static const surfaceEnter = Duration(milliseconds: 300);
  static const surfaceExit = Duration(milliseconds: 200);
  static const skeletonPulse = Duration(milliseconds: 1200);
  static const Curve stateCurve = Curves.easeOut;
  static const Curve enterCurve = Cubic(0.2, 0, 0, 1);
  static const Curve exitCurve = Cubic(0.3, 0, 1, 1);

  static Duration resolve(BuildContext context, Duration duration) {
    return MediaQuery.disableAnimationsOf(context) ? Duration.zero : duration;
  }
}
