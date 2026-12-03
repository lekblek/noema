# Accessibilité (WCAG 2.2 AA)

## 1. Exigences et vérifications obligatoires

1. **Contraste des couleurs** :
   - Texte courant à `4.5:1` minimum. Le seuil WCAG pour le grand texte est `3.0:1` à partir de 18 points typographiques, ou 14 en gras. Vérifier séparément le contraste des graphiques et contrôles concernés à `3.0:1`. [WCAG 2.2, contraste du texte](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html).
   - **Correctif Stitch thème clair** : ne pas utiliser `outline` (`#737873`, ~4.27:1 sur `#FAF9F5`) pour du texte ; utiliser `onSurfaceVariant` (`#434844`) ou `secondary` (`#6E5B3F`).
2. **Cibles tactiles Noema (`>= 48×48dp`)**. Le critère web WCAG 2.5.8 fixe un seuil de 24×24 pixels CSS avec exceptions. [WCAG 2.2, taille minimale des cibles](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html).
   - Tout `IconButton`, bouton pilule, puce de filtre, bouton d'effacement de recherche ou contrôle de lecture doit garantir une zone tactile minimale de `48×48dp`.
3. **Mise à l'échelle dynamique du texte** :
   - Tester jusqu'à `MediaQuery.textScalerOf` = `2.0×`.
   - Utiliser `minHeight` au lieu de hauteurs fixes sur les cartes et boutons contenant du texte.
   - Aucune troncature sur les titres principaux (`displayLgMobile`, `headlineLgMobile` sur Détails/Lecteur).
4. **Lecteurs d'écran (`TalkBack` / `VoiceOver`)** :
   - `Semantics` explicites sur l’emblème quand il porte une information absente du texte adjacent, ainsi que sur les boutons icônes (`Rechercher`, `Paramètres`, `Partager cet épisode`, `Reculer de 15 secondes`, `Avancer de 30 secondes`, `Vitesse de lecture : 1.0 fois`).
   - `liveRegion: true` ou annonces accessibles lors du changement d'état du lecteur (`En lecture`, `En pause`, `Audio indisponible`).
   - Le `Slider` expose la valeur formatée (`14 minutes 28 secondes sur 42 minutes 10`).
5. **Réduction des animations** :
   - Respecter `MediaQuery.disableAnimationsOf(context)` : désactiver les pulsations de chargement et utiliser des transitions instantanées ou fondu minimal.
