# Mouvement et micro-interactions

## 1. Philosophie d'animation

Le mouvement dans Noema doit évoquer la retenue éditoriale : lent, posé, discret, sans aucun rebond élastique ni boucle décorative superflue.

## 2. Courbes et durées canoniques

| Jeton Stitch | Durée Flutter | Courbe Flutter | Usage |
| :--- | :--- | :--- | :--- |
| `state-change` | `Duration(milliseconds: 150)` | `Curves.easeOut` | États bouton, bascule Play/Pause, sélection puce, bascule thème |
| `surface-enter` | `Duration(milliseconds: 300)` | `Cubic(0.2, 0.0, 0.0, 1.0)` | Ouverture du lecteur plein écran, apparition bannière d'état |
| `surface-exit` | `Duration(milliseconds: 200)` | `Cubic(0.3, 0.0, 1.0, 1.0)` | Fermeture du lecteur plein écran, disparition bannière |

## 3. Règles strictes

- **Ce qui est animé** : ouverture/fermeture du lecteur audio (`SlideTransition` verticale discrète + fondu), transition de couleur thème (`AnimatedTheme`), pulsation douce d'opacité (`0.4` ↔ `0.85`, ~`1200ms`) des squelettes de chargement, transition Play/Pause (`AnimatedSwitcher` `150ms`).
- **Ce qui reste immobile** : pas de parallaxe excessive, pas d'animation de mise en page à chaque scroll, pas d'onde sonore clignotante.
- **Accessibilité** : si `MediaQuery.disableAnimationsOf(context)` est vrai, toute durée est ramenée à `Duration.zero` et le squelette reste statique.
