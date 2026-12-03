# Spécifications détaillées des écrans

## SCR-01 — Splash (`noema_splash`)
- **Structure** : en-tête discret (`Édition I` / `v1.0` en `monoSm`), emblème circulaire géométrique Noema (`96×96dp`, `primaryContainer` + trait `onPrimaryContainer`), titre `Noema` (`displayLgMobile`), signature italique `Écouter. Penser. Questionner.` (`headlineMd`, `secondary`), barre de progression fine (`128×4dp`) et mention `Ouverture du sanctuaire…`.
- **Comportement** : initialise Riverpod, préférences locales et restauration de session audio en parallèle, puis redirige vers `/sanctuary` (minimum 400ms visuels si chargement instantané, sans jamais bloquer au-delà de l'init locale).

## SCR-02 — Sanctuaire (`noema_sanctuaire_sombre` et `noema_sanctuaire_clair`)
- **En-tête partagé** : *Noema* (`headlineMd`) + *Écouter. Penser. Questionner.* (`labelSm`, `secondary`), boutons `search` et `tune` (`48×48dp` chacun).
- **Corps scrollable** (espacement `section = 40dp`, padding bas `176dp` si mini-lecteur actif) :
  1. **Réflexion à la une** : bandeau `RÉFLEXION À LA UNE` + `Épisode XX · YY min`, carte bordée `surfaceContainerLow` avec image `h: 192dp`, titre `displayLgMobile`, résumé `bodyMd`, boutons *Écouter l'épisode* (pilule `primary` avec icône `play_arrow`) et *Notes* (lien `secondary`, cible `>= 48dp`).
  2. **Citation éditoriale** : encadrée haut/bas par filet `outlineVariant` 30 %, texte `headlineMd` italique, source `labelSm`.
  3. **Écoutes récentes** : titre `Écoutes récentes` (`headlineLgMobile`) + bouton *Tout voir* (`>= 48dp`), liste de cartes interactives compactes (`64×64dp` pochette, `Thème · XX min`, titre `titleMd`, résumé 1 ligne).

## SCR-03 — Catalogue (`noema_catalogue`)
- **En-tête partagé** : sous-titre *Catalogue des réflexions* + boutons `search` / `tune`.
- **Corps** : titre `Catalogue` (`displayLgMobile`), rangée horizontale scrollable de puces de filtre (`Tous (N)` + un filtre par thème actif, hauteur tactile `48dp` avec zone visuelle `36dp` ou pilule `48dp`), liste séparée par filets `outlineVariant` 30 % (`64×64dp` pochette, thème à gauche, durée `monoSm` à droite, titre `titleMd`, résumé 2 lignes max).
- **Paramètre d'entrée** : supporte `?theme=<slug>` depuis *Thèmes & Sujets*.

## SCR-04 — Thèmes & Sujets (`noema_th_mes_sujets`)
- **En-tête partagé** : sous-titre *Disciplines & Sujets*.
- **Corps** : titre `Thèmes & Sujets`, description dynamique (sans chiffre codé en dur), liste de cartes (`surfaceContainerLow`, bordure `outlineVariant` 40 %, padding `24dp`) affichant `N épisodes` (`monoSm`), titre du thème (`headlineMd`), description courte (`bodyMd`) et flèche `arrow_forward`.

## SCR-05 — Recherche (`noema_r_sultats_de_recherche`)
- **En-tête contextuel** : bouton retour (`48×48dp`) + titre `Recherche` (`headlineMd`).
- **Corps** : champ pilule `48dp` (`search`, champ texte autofocus optionnel, bouton `close` `48×48dp` pour effacer), bandeau compteur (`Résultats pour « … »` et nombre de résultats chargés), liste des résultats, section *Notions liées* (puces cliquables pré-remplissant la recherche).
- **États** : initial (suggestions/notions liées), résultats trouvés, ou SCR-11 (*Aucune réflexion trouvée* + *Explorer les thèmes*).

## SCR-06 — Détails de l'épisode (`noema_d_tails_de_l_pisode`)
- **En-tête contextuel** : bouton retour + bouton partage (`ios_share` / `share`, `48×48dp`).
- **Corps** : pochette centrée `192×192dp` (`rounded-md`), sur-titre `Thème · Épisode XX`, titre complet (`displayLgMobile`, sans troncature), métadonnées `XX min · DD mois YYYY` (`monoSm`), bouton pleine largeur *Écouter l'épisode* (ou *Reprendre à MM:SS* si progression > 0s et non terminé, ou *Réécouter* si terminé), section *Argument philosophique* (`bodyLg` + intervenant `bodyMd`), bloc *Questions abordées* (`surfaceContainerLow`, liste à puces).

## SCR-07 — Lecteur audio plein écran (`noema_lecteur_audio`)
- **Barre supérieure** : bouton réduire (`keyboard_arrow_down`, `48×48dp`), badge d'état centré (`En lecture · Thème`), bouton notes (`article`, `48×48dp` vers SCR-06).
- **Zone centrale** : pochette `maxWidth: 280dp` carrée (`aspectRatio: 1`), titre (`headlineLgMobile`, centré), sous-titre `Épisode XX · Intervenant`, bannière contextuelle d'erreur/indisponibilité (`errorContainer` + bouton *Réessayer* `48dp`) affichée uniquement si erreur.
- **Contrôles** : Slider de progression + temps courant / durée totale (`monoSm`, `tabular-nums`), rangée principale `-15s` (`56×56dp`), Play/Pause/Replay (`72×72dp`, `primary`), `+30s` (`56×56dp`). Pendant `buffering`, indicateur de chargement et désactivation visuelle/tactile des boutons de saut.
- **Pied** : bouton vitesse (`1.0×`, `48dp` min, ouvre un menu/sélecteur `0.8×, 1.0×, 1.25×, 1.5×, 2.0×` ou cycle accessible) et bouton *Partager* (`48dp` min).
- *(Exclusion QA : ne pas inclure la rangée `.pstate-btn` de prévisualisation).*

## SCR-08 — Paramètres (`noema_param_tres`)
- **Sections** :
  1. *Apparence* : interrupteur `Switch` *Thème sombre (Obsidienne)* + option *Suivre le système*.
  2. *Écoute & Audio* : sélecteur interactif *Vitesse par défaut* (`0.8×` à `2.0×`) et interrupteur *Lecture continue* (désactivée par défaut).
  3. *À propos* : lien vers SCR-09 *À propos de Noema*.
- *(Exclusion QA : ne pas inclure les liens de diagnostic Stitch vers chargement/erreur/aperçu clair).*

## SCR-09 — À propos (`noema_propos`)
- **Contenu** : emblème circulaire `64×64dp`, titre `Noema`, signature italique, deux paragraphes éditoriaux, bloc *Engagements du sanctuaire* (3 points), pied *Version de l'édition* dynamique (`package_info_plus`).

## SCR-10 / SCR-11 / SCR-12 — États résilients
- **SCR-10 (Chargement)** : squelettes calmes à pulsation douce d'opacité (`surfaceContainerLow` / `surfaceContainerHigh`), respectant `disableAnimationsOf`.
- **SCR-11 (État vide)** : icône `search_off` dans cercle `64dp`, titre `Aucune réflexion trouvée`, message explicatif, bouton secondaire `Explorer les thèmes`.
- **SCR-12 (Erreur réseau)** : icône `cloud_off` dans cercle `errorContainer` `64dp`, titre `Connexion interrompue`, message explicatif, bouton primaire `Réessayer la connexion` et bouton secondaire `Consulter le catalogue hors-ligne` (actif si cache local présent).
