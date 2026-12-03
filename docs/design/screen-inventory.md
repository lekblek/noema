# Inventaire des écrans (Screen Inventory)

| ID | Écran | Référence Stitch | Route GoRouter prévue | Tab / Type | Mini-lecteur |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **SCR-01** | Écran de lancement (*Splash*) | `noema_splash` | `/splash` | Initialisation | Non |
| **SCR-02** | Sanctuaire (Accueil éditorial) | `noema_sanctuaire_sombre` / `clair` | `/sanctuary` | Onglet 1 (Shell) | Oui (si actif) |
| **SCR-03** | Catalogue des épisodes | `noema_catalogue` | `/catalogue` | Onglet 2 (Shell) | Oui (si actif) |
| **SCR-04** | Thèmes & Sujets | `noema_th_mes_sujets` | `/themes` | Onglet 3 (Shell) | Oui (si actif) |
| **SCR-05** | Recherche et résultats | `noema_r_sultats_de_recherche` | `/search` | Push plein écran | Oui (si actif) |
| **SCR-06** | Détails de l'épisode | `noema_d_tails_de_l_pisode` | `/episodes/:slug` | Push plein écran | Optionnel (si autre épisode en lecture) |
| **SCR-07** | Lecteur audio plein écran | `noema_lecteur_audio` | `/player` | Modale verticale / Route | Non (remplacé par lecteur plein) |
| **SCR-08** | Paramètres | `noema_param_tres` | `/settings` | Push plein écran | Non |
| **SCR-09** | À propos de Noema | `noema_propos` | `/settings/about` | Push plein écran | Non |
| **SCR-10** | État de chargement (Skeleton) | `noema_tat_de_chargement` | État intégré dans SCR-02/03/04 | État de vue | Non |
| **SCR-11** | État vide (Recherche) | `noema_tat_vide` | État intégré dans SCR-05/03 | État de vue | Oui (si actif) |
| **SCR-12** | Erreur réseau | `noema_erreur_r_seau` | État intégré dans SCR-02/03 | État de vue | Non |
