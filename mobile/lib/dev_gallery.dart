import 'package:flutter/foundation.dart';
import 'package:flutter/widgets.dart';

import 'app.dart';
import 'dev/component_gallery.dart';

void main() {
  runApp(kReleaseMode ? const NoemaApp() : const NoemaComponentGallery());
}
