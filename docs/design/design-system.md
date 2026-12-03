# Système de design — Noema

Le système de design **Noema — Sanctuaire Éditorial** traduit l'esthétique d'une revue philosophique contemporaine en composants natifs Material 3 personnalisés.

## 1. Principes fondateurs

- **Couches tonales (*Tonal Layering*)** : la hiérarchie s'exprime par la progression de luminance entre surfaces (`surface` → `surfaceContainerLow` → `surfaceContainer` → `surfaceContainerHigh`), parfois soulignée d'un filet `outlineVariant` à 30–40 % d'opacité.
- **Interdictions stylistiques** : aucun `BackdropFilter`, aucun flou glassmorphique, aucune ombre portée lourde (`elevation: 0` par défaut), aucun dégradé saturé bleu/violet, aucun emoji décoratif.
- **Double encodage d'état** : aucun état n'est communiqué par la couleur seule ; chaque état associe icône + libellé textuel ou changement de forme.
- **Thème par défaut** : **Sombre (*Obsidienne* `#121412`)**, optimisé pour l'écoute contemplative et nocturne, avec bascule fluide vers **Clair (*Ivoire* `#FAF9F5`)** ou suivi du thème système.

## 2. Ergonomie et mise en page

- **Grille** : colonne unique fluide avec marge horizontale `24dp` (`pageMargin`) sur mobile (`< 600dp`), centrée dans une contrainte `maxWidth: 560dp` sur tablette / pliable (`>= 600dp`) pour préserver une longueur de ligne de 45–75 caractères.
- **Zone du pouce** : barre de navigation à 3 onglets (*Sanctuaire*, *Catalogue*, *Thèmes*) et mini-lecteur persistant groupés en bas d'écran, protégés par `SafeArea`.
- **Dégagement bas de liste** : `176dp` (`pb-44`) sur les écrans contenant mini-lecteur + barre de navigation afin qu'aucune carte ne soit masquée.

## 3. Voix et micro-copie

- **Langue** : français soutenu mais accessible, calme et sans emphase publicitaire.
- **Casse** : casse de phrase (*Sentence case*) pour titres, boutons et étiquettes.
- **Lexique normalisé** : *Épisode*, *Thème*, *Réflexion*, *Sanctuaire* (ne pas mélanger *podcast*, *émission*, *chapitre*).
- **Chiffres tabulaires** : `42 min`, `14:28 / 42:10`, `-15s`, `+30s`, `1.0×`.
