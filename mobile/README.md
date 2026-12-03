# Application Noema

La phase 03 livre le point d’entrée de l’application et ses composants natifs Material 3. Android et iOS utilisent l’identifiant provisoire `app.noema.podcast`. La configuration native iOS requiert macOS et Xcode pour la recette.

## Lancer sur Windows

Installer Visual Studio ou ses Build Tools avec la charge **Développement Desktop en C++**. Vérifier la chaîne Windows avec `flutter doctor -v`. Si Flutter signale une erreur de liens symboliques pour les plugins, activer le **Mode développeur** dans les paramètres Windows. [Configuration Windows de Flutter](https://docs.flutter.dev/platform-integration/windows/setup).

Depuis la racine du dépôt.

```powershell
Set-Location mobile
flutter pub get
flutter run -d windows
```

Pour lancer la galerie sur Windows, exécuter `flutter run -d windows -t lib/dev_gallery.dart`. Pour compiler la version Windows x64, exécuter `flutter build windows --release`. L’exécutable et ses ressources se trouvent dans `build/windows/x64/runner/Release/`. Conserver le dossier avec ses DLL et son répertoire `data/`.

## Lancer sur un émulateur Android

Depuis la racine du dépôt, avec Flutter et un émulateur Android configurés.

```powershell
Set-Location mobile
flutter pub get
flutter devices
flutter run -d emulator-5554
```

La galerie de développement utilise des données synthétiques. Elle permet de changer de thème et de simuler les textes longs, le texte agrandi, le mouvement réduit et les états de chargement, d’erreur et de résultat vide. Une compilation release du point d’entrée de la galerie affiche l’application standard.

```powershell
flutter run -d emulator-5554 -t lib/dev_gallery.dart
```

## Organisation

- `lib/app.dart` applique la locale française et les thèmes Ivoire et Obsidienne.
- `lib/core/theme/` contient les couleurs, styles typographiques, espacements, rayons et durées.
- `lib/core/widgets/` reçoit des valeurs de présentation et des callbacks. Les cartes acceptent un `ImageProvider` ou utilisent la couverture embarquée.
- `lib/features/splash/` contient l’écran d’ouverture. Voir la [passation phase 04](../docs/development/phase-04-handoff.md) pour l’intégration éditoriale.
- `lib/dev/` et `integration_test/` hébergent la galerie et sa recette Android.

## Vérifier

```powershell
dart format --output=none --set-exit-if-changed .
flutter analyze
flutter test
flutter test --coverage
flutter build apk --debug
flutter test -d emulator-5554 integration_test/gallery_test.dart
```

Les [preuves de validation](../docs/audits/phase-03/validation-evidence.md) décrivent la chaîne Windows utilisée et l’environnement de référence des tests golden. Voir aussi les [sources des ressources](../docs/audits/phase-03/asset-provenance.md).
