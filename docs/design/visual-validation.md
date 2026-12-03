# Stratégie de validation visuelle

## 1. Objectif

Garantir que l'application Flutter reconstruite nativement respecte fidèlement l'esthétique des 13 écrans `design/stitch/*/code.html`, dans les deux thèmes (*Obsidienne* et *Ivoire*) et sur différentes densités d'écran.

## 2. Référence des composants de phase 03

La [revue du socle](../audits/phase-03/visual-review.md) relie les treize composants aux maquettes. Les golden tests isolent chaque composant dans les deux thèmes, avec les polices embarquées. Les captures Android contrôlent la composition et les zones de sécurité de la galerie.

## 3. Méthode de contrôle en Phase 04 / 05 / 06

1. **Golden Tests Flutter (`matchesGoldenFile`)** :
   - Générer et valider des captures de référence pour chaque écran clé et composant critique en thème sombre ET en thème clair :
     - `SanctuaryScreen` (sombre + clair)
     - `CatalogueScreen` (avec filtre actif + liste)
     - `ThemesScreen`
     - `SearchScreen` (résultats + état vide)
     - `EpisodeDetailScreen`
     - `AudioPlayerScreen` (états `playing`, `buffering`, `unavailable`, `completed`)
     - `SettingsScreen` & `AboutScreen`
     - `LoadingState`, `NetworkErrorState`
2. **Contrôle manuel côte à côte** :
   - Comparaison visuelle entre l'émulateur Android (viewport `390×844` / `412×915`) et le rendu des `code.html` dans un navigateur.
   - Vérification de l'absence de débordement (`RenderFlex overflow`) avec `textScaler` = `1.0×`, `1.5×`, `2.0×`.
3. **Checklist de conformité** :
   - Marges latérales `24dp` respectées.
   - Mini-lecteur ne masque aucun élément de liste en fin de scroll (`pb-44`).
   - Icônes pleines (`FILL: 1`) réservées à l'onglet actif et au bouton Play/Pause principal.
   - Police `Playfair` présente sur tous les titres éditoriaux et citations, `Source Code Pro` tabulaire sur tous les repères temporels.
