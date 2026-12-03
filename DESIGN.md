# DESIGN.md — Identité visuelle et système de design Noema

Ce document synthétise le système de design de **Noema** (*Sanctuaire Éditorial*), issu de `design/stitch/noema_design_system.md` et audité dans [docs/design/stitch-export-audit.md](docs/design/stitch-export-audit.md).

## 1. Direction artistique

- **Concept** : Sanctuaire éditorial contemplatif, inspiré des revues littéraires contemporaines.
- **Principes** :
  - **Silence visuel** : espace négatif généreux, marges latérales de `24dp`, séparation de sections de `40dp`.
  - **Couches tonales (*Tonal Layering*)** : aucune ombre portée lourde, aucun flou d'arrière-plan (`BackdropFilter` interdit), aucun dégradé tapageur.
  - **Ergonomie à une main** : navigation principale (3 onglets : *Sanctuaire*, *Catalogue*, *Thèmes*) et mini-lecteur persistant ancrés dans le tiers inférieur.
  - **Double signal d'état** : chaque état (lecture, pause, tampon, erreur, terminé) s'exprime par icône + texte/forme, jamais par la couleur seule.

## 2. Palette de couleurs

- **Couleurs de marque** : Obsidienne `#121412`, Vert sauge `#2E4035`, Sable `#C8B08E`, Ivoire `#FAF9F5`.
- **Thème sombre (par défaut)** : fond `#121412` (jamais `#000000` pur), surfaces tonales `#1A1C1A` → `#333533`, action primaire `#B7CCBD` (texte `#23342A`), accent éditorial `#DCC3A0`.
- **Thème clair** : fond `#FAF9F5`, surfaces tonales `#FFFFFF` / `#F4F4F0` → `#E2E3DF`, action primaire `#182A20` (texte `#FFFFFF`), accent `#6E5B3F`.
- **Correction d'accessibilité obligatoire par rapport aux exports HTML** : en thème clair, les textes secondaires/métadonnées de `12px` doivent utiliser `onSurfaceVariant` (`#434844`, contraste 8,86:1 sur Ivoire) ou `secondary` (`#6E5B3F`, contraste 6,17:1 sur Ivoire) et non `outline` (`#737873`, contraste ~4.27:1 < 4.5:1).

## 3. Typographie

- **Playfair** (`display`, `headline`) : titres d'épisodes, citations et en-têtes éditoriaux.
- **Poppins** (`title`, `body`, `label`) : descriptions, navigation et libellés d'actions.
- **Source Code Pro** (`mono`, `FontFeature.tabularFigures()`) : durées (`42 min`), curseurs temporels (`14:28 / 42:10`), sauts (`-15s`, `+30s`) et vitesses (`1.0×`).
- **Polices embarquées** : les fichiers TTF sous licence SIL OFL 1.1 doivent être embarqués dans les assets Flutter pour garantir le rendu hors-ligne.

## 4. Architecture Flutter & Références détaillées

Pour l'implémentation complète, consulter :
- [docs/design/design-system.md](docs/design/design-system.md)
- [docs/design/design-tokens.md](docs/design/design-tokens.md)
- [docs/design/screen-inventory.md](docs/design/screen-inventory.md)
- [docs/design/screen-specifications.md](docs/design/screen-specifications.md)
- [docs/design/component-inventory.md](docs/design/component-inventory.md)
- [docs/design/accessibility.md](docs/design/accessibility.md)
- [docs/design/flutter-design-mapping.md](docs/design/flutter-design-mapping.md)
