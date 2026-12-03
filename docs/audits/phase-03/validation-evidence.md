# Preuves de validation — Phase 03

## Poste et configuration

La phase est partie de `97d2c1ab1a222d156b62cfc884391adfe0da0dea` avec un arbre de travail propre. Flutter stable 3.50.1 (`ae9b586f34`) et Dart 3.14.0 ont été contrôlés avec leurs commandes de version. `flutter doctor -v`, `flutter devices`, `flutter emulators`, `adb version` et `adb devices` ont servi à examiner l’environnement.

| Outil ou étape | Valeur observée |
| --- | --- |
| Hôte | Windows 11 |
| Compilation Android | Temurin 25.0.4.1, Gradle 9.5.0, AGP 9.3.1, Kotlin 2.4.20 |
| SDK Android de l’APK | min 24, cible et compilation 36, ABI arm64-v8a / armeabi-v7a / x86_64 |
| Plateforme de recette | Image système Android API 35, Google Play, x86_64, profil Pixel 7 Pro |
| Émulateur et pont Android | Android Emulator 37.3.10.0, ADB 37.0.3 (protocole 1.0.41) |
| Application Android | `app.noema.podcast`, version `0.3.0+1` |
| iOS | Runner et icône configurés. Compilation et recette requièrent macOS et Xcode. |

L’APK debug standard a été généré avec Temurin. La découverte Flutter d’Android Studio a rencontré un fichier `.home` manquant et le JBR découvert est devenu indisponible lors du premier essai. Les commandes suivantes ont utilisé un `LOCALAPPDATA` temporaire propre au processus et ont conservé les chemins de cache Pub et du SDK Android d’origine via les variables d’environnement. Aucun changement global de version n’a été nécessaire.

## Commandes locales

Exécutées depuis `mobile/`. Les commandes de test et de build peuvent utiliser `--no-pub` après la résolution explicite. Les tests partageant `build/unit_test_assets` s’exécutent en série.

| Commande | Résultat |
| --- | --- |
| `flutter pub get` | Résolution et verrou valides |
| `dart format --output=none --set-exit-if-changed .` | 21 fichiers Dart conformes |
| `flutter analyze --no-pub` | Aucun problème |
| `flutter test --no-pub` | 115 réussites |
| `flutter test --coverage --no-pub` | 115 réussites, 497/532 lignes exécutées (93,42 %) |
| `flutter pub outdated` | Dépendances directes et de développement à jour. Trois transitives à leur version maximale résoluble. |
| `flutter build apk --debug --no-pub` | APK standard généré dans `mobile/build/app/outputs/flutter-apk/app-debug.apk`. |
| `flutter test --no-pub -d emulator-5556 integration_test/gallery_test.dart` | 1 scénario Android réussi. |

Le ratio `LH / LF` dans `coverage/lcov.info` couvre les lignes Dart instrumentées par la suite Flutter. Les branches, le code natif et les fonctionnalités futures relèvent de mesures distinctes.

### Tests de composants et golden

- Cinq tests de jetons, thèmes, contrastes, styles et durées.
- 78 scénarios ciblés (13 composants × 2 thèmes × 3 tailles de texte). Ils vérifient les cibles Android de 48 dp, les libellés accessibles et l’absence d’exception avec le texte long. Le test à 2× utilise une largeur de 320 dp.
- Six autres tests de widgets couvrent le démarrage en français, les boutons, la recherche, les callbacks, le chargement statique et les commandes de la galerie.
- 26 tests golden réalisés sur Windows avec Flutter 3.50.1, à un DPR de 1, avec tailles logiques fixes (390 × 844 en sombre, 412 × 915 en clair), locale française et réduction du mouvement. Ils chargent les vraies polices avant le rendu. La revue a corrigé le fond du banc de test et a renouvelé les deux seules références de l’en-tête après l’ajustement de sa largeur. Des changements de moteur ou de plateforme peuvent modifier la rasterisation. Comparer le diff visuellement avant toute mise à jour des références.

### Ratios calculés

| Usage | Obsidienne | Ivoire |
| --- | ---: | ---: |
| Texte sur surface | 14,36:1 | 16,27:1 |
| Métadonnées sur carte | 10,09:1 | 8,47:1 |
| Accent sable sur carte | 10,09:1 | 5,89:1 |
| Bordure du champ sur sa surface | 5,41:1 | 4,08:1 |

Le seuil des textes testés est de 4,5:1, y compris pour les titres. Les bordures et le focus sont vérifiés au seuil non textuel de 3:1.

## Recette Android

Le premier profil Pixel 7 Pro disposait de 306 Mo sur `/data` et a refusé l’APK. La recette finale a utilisé un profil dédié de même modèle et de même image système, `Noema_Phase_03` sur `emulator-5556`. L’APK standard a été installé avec ADB et lancé par `am start -W`. L’empreinte SHA-256 de l’APK standard final est `79F51648603206F9DA0F0A50A4A57C7135A87C9ADA0EB0C9AA562E0E94A06A1C`.

La galerie a été lancée par `flutter run --no-resident -d emulator-5556 -t lib/dev_gallery.dart`. Les tailles Android étaient 780 × 1688 et 824 × 1830 pixels à 320 dpi, soit 390 × 844 et 412 × 915 dp. Les captures ont montré le respect des marges système, les thèmes et les trois réglages de texte. La recherche et les contrôles ont été examinés avec la hiérarchie Android. L’activation TalkBack et l’exploration tactile ont été confirmées par `dumpsys accessibility`, avec focus visible sur la galerie. La synthèse vocale n’a pas été écoutée sur cet émulateur démarré sans audio.

La galerie a affiché le repli et ses polices après un démarrage à froid sans réseau par défaut (`Active default network: none`, mode avion et Wi-Fi coupé). Le même contrôle a été effectué après activation des textes longs et du mouvement réduit à 2×. Le filtre du log Android par processus n’a relevé ni exception Flutter ni `RenderFlex overflow` sur ce parcours. Les [captures inspectées](visual-review.md#captures-android) en rendent compte.

## Dépendances et contrôles

Le groupe MIT comprend Riverpod, Dio, Freezed et ses annotations, le cache d’images, Drift et son générateur. Le groupe BSD-3-Clause comprend GoRouter, Material UI, les annotations et la génération JSON, les plugins Plus, Shared Preferences, Flutter Lints et Build Runner. Material Symbols utilise Apache 2.0. Les licences ont été contrôlées dans le cache de la résolution. `material_ui` 1.12.0 suit la [migration officielle Flutter 3.50](https://docs.flutter.dev/release/breaking-changes/material-ui-and-cupertino-ui). Les dépendances d’intégration prévues sont verrouillées dans [pubspec.lock](../../../mobile/pubspec.lock).

Une requête OSV `querybatch` a vérifié les 137 paquets hébergés et leurs versions verrouillées dans l’écosystème Pub, sans avis retourné. `cross_file`, `material_color_utilities` et `test_api` ont une version amont plus récente, hors des contraintes actuellement résolues. Voir les [avis de sécurité Dart](https://dart.dev/tools/pub/security-advisories).

Les octets des sept fichiers de police et de licence ont été contrôlés par SHA-256. FontTools a confirmé les accents français utilisés (`ÉéœçÀù`), les axes variables, les graisses statiques et la largeur égale des dix chiffres de Source Code Pro. La régénération des 22 PNG d’identité a produit des empreintes identiques. Voir la [provenance](asset-provenance.md).

L’inspection du code et des manifestes a recherché traqueurs, téléchargement de ressources, exceptions HTTP globales, permissions et motifs de secrets. Le manifeste principal omet les permissions réseau à ce stade. L’APK debug contient la permission Internet du manifeste debug pour le service Dart et la permission de réception interne ajoutée par AndroidX. Le bundle iOS conserve le comportement ATS par défaut. Le contrôle des motifs usuels de secrets sur les fichiers texte ne remplace pas un scanner complet.
