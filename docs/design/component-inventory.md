# Inventaire des composants UI (Component Inventory)

| Composant | Variantes / Marqueur Stitch | Description & Widgets Flutter |
| :--- | :--- | :--- |
| **NoemaHeader** | En-tête partagé / contextuel | `NoemaAppBar` (titre marque + signature + actions `48×48dp` ou bouton retour `arrow_back`) |
| **NoemaBottomNav** | Navigation 3 onglets | `Sanctuaire` (`spa`), `Catalogue` (`library_books`), `Thèmes` (`interests`), icône pleine sur l'actif |
| **MiniPlayerBar** | Persistant en bas | `surfaceContainerLow`, miniature `44×44dp`, titre + `État · MM:SS / MM:SS`, bouton `48×48dp`, barre de progression `4dp` |
| **NoemaPrimaryButton** | `button-primary`, `button-with-icon` | `FilledButton` pilule (`height >= 48dp`, `primary` / `onPrimary`, option icône `20dp`) |
| **NoemaSecondaryButton** | `button-secondary` | `OutlinedButton` pilule (`height >= 48dp`, bordure `outlineVariant`) |
| **NoemaIconButton** | `button-icon` | `IconButton` contraint `minWidth: 48, minHeight: 48` |
| **FeaturedEpisodeCard** | Article à la une | Carte `surfaceContainerLow`, bordure `outlineVariant` 40 %, image `192dp`, titre, résumé, actions |
| **EpisodeListCard** | `card-interactive` | Carte ou ligne `64×64dp` pochette, thème, durée tabulaire, titre, résumé |
| **ThemeCategoryCard** | Carte discipline | Carte `surfaceContainerLow`, compteur `monoSm`, titre `headlineMd`, description, `arrow_forward` |
| **NoemaFilterChip** | `.filter-chip` | Pilule filtrable `ChoiceChip` personnalisée avec zone tactile `48dp` |
| **NoemaSearchBar** | `searchbar-standard` | Conteneur pilule `48dp`, icône loupe, `TextField`, bouton effacer `48×48dp` |
| **EditorialQuoteBlock** | Citation *Cahiers de Noema* | Bloc bordé haut/bas (`outlineVariant` 30 %), citation italique `headlineMd` + source |
| **NoemaEmblem** | Emblème géométrique | `CustomPainter` reproduisant le SVG Stitch (cercles concentriques + pointillés + axe) |
| **PlaybackStateBanner** | `#state-banner` | Bannière `errorContainer` avec `error_outline`, message et bouton `Réessayer` (`>= 48dp`) |
| **NoemaSkeletonCard** | État chargement | Blocs tonaux `surfaceContainerHigh` avec animation d'opacité douce |
| **NoemaEmptyState** / **NoemaErrorState** | États vides et erreur | Vues centrées réutilisables avec icône circulaire `64dp`, texte et CTA |
