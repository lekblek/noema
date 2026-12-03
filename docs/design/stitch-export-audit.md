# Audit complet des exports Google Stitch

Ce document consigne l'analyse exhaustive de `design/stitch/noema_design_system.md` et des 13 fichiers `design/stitch/*/code.html`. Les exports originaux sont conservés intacts en lecture seule.

---

## 1. Inventaire des fichiers audités

- `design/stitch/noema_design_system.md` (292 lignes)
- 13 écrans `code.html` :
  1. `noema_splash` (mode sombre)
  2. `noema_sanctuaire_clair` (mode clair explicite)
  3. `noema_sanctuaire_sombre` (mode sombre)
  4. `noema_catalogue` (mode sombre)
  5. `noema_th_mes_sujets` (mode sombre)
  6. `noema_r_sultats_de_recherche` (mode sombre)
  7. `noema_d_tails_de_l_pisode` (mode sombre)
  8. `noema_lecteur_audio` (mode sombre)
  9. `noema_param_tres` (mode sombre)
  10. `noema_propos` (mode sombre)
  11. `noema_tat_de_chargement` (mode sombre)
  12. `noema_tat_vide` (mode sombre)
  13. `noema_erreur_r_seau` (mode sombre)

---

## 2. Analyse de l'identité visuelle

- **Palette** : dualité organique claire (*Ivoire* `#FAF9F5`) et sombre (*Obsidienne* `#121412`, jamais `#000000`), ancrée par le vert sauge (`#2E4035` / `#B7CCBD`) et le sable chaud (`#6E5B3F` / `#DCC3A0`).
- **Typographie** : `Playfair` (display/headline), `Poppins` (title/body/label) et `Source Code Pro` (mono avec `tabular-nums`).
- **Espacements et grille** : colonne mobile centrée (`max-w-md`), marges `24px` (`page-margin`), pas de `8px` (`4`, `8`, `16`, `24`, `32`, `40`), `pb-44` (`176px`) lorsque le mini-lecteur + barre de navigation sont présents.
- **Couches tonales** : surfaces imbriquées (`surface-container-low` `#1A1C1A` / `#F4F4F0`) avec bordures `outline-variant` à opacité `30–40 %`. Aucun `backdrop-blur`, aucune ombre portée lourde.
- **Illustrations et emblème** : SVG géométrique minimaliste (deux cercles concentriques, cercle intérieur en pointillés `stroke-dasharray="2 3"`, axe vertical sur le Splash) présent sur `noema_splash` et `noema_propos`.

---

## 3. Dépendances externes et exploitabilité légale / technique

| Ressource dans les HTML | URL / Source | Exploitabilité technique & légale | Décision Flutter |
| :--- | :--- | :--- | :--- |
| Tailwind CSS CDN | `https://cdn.tailwindcss.com` | Outil de prévisualisation web uniquement | Non utilisé (widgets natifs Flutter) |
| Polices Google Fonts (`Playfair`, `Poppins`, `Source Code Pro`) | `fonts.googleapis.com` | Licences **SIL Open Font License 1.1** (libre, usage commercial autorisé) | **Télécharger et embarquer les `.ttf` dans `mobile/assets/fonts/`** pour fonctionnement hors-ligne garanti |
| Icônes `Material Symbols Outlined` | `fonts.googleapis.com` | Licence **Apache 2.0** | Utiliser le package `material_symbols_icons` ou police embarquée / `Icons.*` |
| 5 URL de couverture distinctes, 21 occurrences | `https://lh3.googleusercontent.com/aida/...` | **BLOQUANT en production** : URLs CDN temporaires/signées générées par Stitch ; risque d'expiration, d'absence de SLA et de droits d'exploitation non maîtrisés | **Interdit en production**. Remplacé par des couvertures propriétaires hébergées sur le stockage objet du projet (local en dev / GCS en prod) + placeholder vectoriel local en fallback |

---

## 4. Ressources et fichiers manquants

1. **Dossier `components/` manquant** : `noema_design_system.md` (lignes 284–292) référence `@components/button.html`, `card.html`, `list.html`, `searchbar.html`, `typography.html`, absents de `design/stitch/`. Toutefois, les variantes principales sont présentes directement dans les écrans via attributs `data-component-id` (`button-primary`, `button-secondary`, `button-with-icon`, `card-interactive`, `searchbar-standard`).
2. **Maquettes en thème clair pour 12 écrans sur 13** : seul `noema_sanctuaire_clair` est exporté en mode clair (`<html>` sans `class="dark"`). Les 12 autres écrans définissent les classes `light-*`, mais doivent être validés visuellement en thème clair lors de l'implémentation Flutter.

---

## 5. Écarts de contraste WCAG et de taille tactile Noema

### A. Contraste insuffisant en thème clair
- Plusieurs écrans (`noema_catalogue`, `noema_d_tails_de_l_pisode`, `noema_lecteur_audio`, `noema_r_sultats_de_recherche`, `noema_param_tres`, `noema_propos`, `noema_splash`) appliquent `text-light-outline` (`#737873`) sur du texte `12px` (`mono-sm`, `label-sm`) sur fond `#FAF9F5` ou `#F4F4F0`.
- **Mesure** : `#737873` sur `#FAF9F5` donne un ratio de **4,27:1** et atteint **4,08:1** sur `#F4F4F0` (< `4.5:1` requis par WCAG AA). `noema_sanctuaire_clair` avait d'ailleurs corrigé ce point en utilisant `text-light-on-surface-variant` (`#434844`, ratio 8,86:1 sur Ivoire et 8,47:1 sur `#F4F4F0`).
- **Correction obligatoire en Flutter** : tout texte `12px`/`14px` en thème clair doit utiliser `colorScheme.onSurfaceVariant` (`#434844`) ou `colorScheme.secondary` (`#6E5B3F`, ratio 6,17:1 sur Ivoire et 5,89:1 sur `#F4F4F0`), jamais `outline`.

### B. Cibles tactiles inférieures au seuil Noema de `48×48dp`
- `noema_catalogue` : `.filter-chip` a `min-h-[36px]`.
- `noema_r_sultats_de_recherche` : bouton d'effacement `w-[36px] h-[36px]` et puces *Notions liées* `min-h-[36px]`.
- `noema_lecteur_audio` : `#state-retry-btn` (`min-h-[36px]`) et sélecteur QA `.pstate-btn` (`min-h-[32px]`).
- `noema_splash` et `noema_erreur_r_seau` : liens secondaires `min-h-[44px]`.
- **Correction obligatoire en Flutter** : envelopper ou dimensionner tout élément interactif à `minWidth: 48, minHeight: 48` (ou `MaterialTapTargetSize.padded` + hauteur >= 48dp).

---

## 6. Incohérences fonctionnelles et éditoriales relevées

1. **Nombre de thèmes dans `noema_th_mes_sujets`** : le sous-titre annonce *« Six axes d'interrogation »*, mais seules **4 cartes** sont présentes (`Conscience & Esprit`, `Existence & Liberté`, `Psychologie des profondeurs`, `Éthique & Nature humaine`). En Flutter, le texte et le compteur seront pilotés dynamiquement par les données de l'API (pas de nombre figé en dur).
2. **Discordance catégories vs filtres dans `noema_catalogue`** : les filtres affichent `Tous (5)`, `Conscience`, `Existence`, `Psychologie`, mais la carte 3 affiche le libellé `Épistémologie` (`data-category="existence"`) et la carte 5 `Nature humaine` (`data-category="psychologie"`). En production, chaque épisode possède un `theme_id` canonique issu de l'API et les puces sont générées dynamiquement depuis `/v1/themes`.
3. **Libellé du mini-lecteur** : `noema_sanctuaire_*` et `noema_catalogue` affichent `En lecture · 14:28 / 42:10` (conforme au double signal d'état), alors que `noema_th_mes_sujets` et `noema_r_sultats_de_recherche` omettent le préfixe d'état (`14:28 / 42:10`). En Flutter, le composant `MiniPlayerBar` unique affichera toujours l'état textuel (`En lecture ·`, `En pause ·`, `Chargement…`).
4. **Éléments purement QA dans les maquettes** :
   - `noema_lecteur_audio` : barre de 5 boutons *États de lecture* (`Lecture / Pause / Tampon / Indisponible / Terminée`) — **outil de QA design à ne pas inclure en production**.
   - `noema_param_tres` : liens *Aperçu du sanctuaire en thème clair*, *État : Chargement* et *État : Erreur réseau* — **liens de maquette à ne pas inclure en production**.
   - `noema_param_tres` : les lignes *Vitesse par défaut* et *Lecture continue* ne sont pas cliquables dans le HTML alors qu'elles doivent être interactives dans le MVP.
5. **Liens HTML relatifs hétérogènes** : les `href` (`../home/Home.html`, `../categories/Categories.html`, etc.) ne correspondent pas aux noms de dossiers exportés (`noema_sanctuaire_sombre`, `noema_th_mes_sujets`, etc.) — sans impact sur Flutter car `GoRouter` gère les routes nommées.
6. **Écran Détails sans mini-lecteur ni reprise explicite** : à spécifier clairement dans `screen-specifications.md` (afficher « Reprendre · MM:SS » si progression locale > 0, et masquer ou conserver le mini-lecteur selon si l'épisode affiché est déjà en cours).
