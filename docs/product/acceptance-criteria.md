# Critères d'acceptation (MVP)

| User Story | Critères d'acceptation vérifiables |
| :--- | :--- |
| **US-01** | Au premier lancement, aucun écran de connexion n'apparaît ; après le splash (< 1,5 s), le Sanctuaire affiche l'épisode à la une, la citation et les épisodes récents. |
| **US-02** | Le Catalogue affiche tous les épisodes publiés ; cliquer sur une puce de thème filtre la liste sans appel bloquant inutile et met à jour l'état sélectionné (`Semantics.selected`). |
| **US-03** | L'écran Thèmes affiche toutes les catégories actives issues de l'API avec leur nombre exact d'épisodes ; toucher une catégorie navigue vers le Catalogue pré-filtré sur cette catégorie. |
| **US-04** | La recherche filtre après saisie (debounce ~300 ms ou soumission clavier) ; si 0 résultat, l'état vide s'affiche avec le bouton *Explorer les thèmes* ; le bouton effacer réinitialise la requête. |
| **US-05** | La fiche épisode affiche couverture, thème, numéro, titre complet (sans troncature), durée, date, intervenant, argument, liste des questions et boutons *Écouter* / *Partager*. |
| **US-06** | Le lecteur plein écran met à jour la position en temps réel (`tabular-nums`), applique `-15s` / `+30s` bornés à `[0, durée]`, change la vitesse (`0.8×`..`2.0×`) immédiatement sur `just_audio`, et gère les 5 états (lecture, pause, tampon, indisponible, terminé). |
| **US-07** | Le mini-lecteur reste visible et synchronisé sur Sanctuaire, Catalogue, Thèmes et Recherche dès qu'un épisode a été chargé/repris ; un tap sur la zone titre ouvre le lecteur plein écran ; les listes conservent un padding bas suffisant pour ne pas être masquées. |
| **US-08** | L'audio continue après mise en arrière-plan ou verrouillage ; notification Android et Centre de contrôle iOS affichent titre, auteur, pochette et boutons Play/Pause, -15s/+30s ; les appels entrants mettent en pause. |
| **US-09** | Quitter et relancer l'application restaure le dernier épisode et sa position à +-2 secondes près, ainsi que le progrès individuel sur la fiche épisode. |
| **US-10** | Toucher Partager ouvre la feuille native OS contenant titre de l'épisode, nom Noema et URL partageable. |
| **US-11** | Le basculement clair/sombre s'applique immédiatement à toute l'application et persiste après redémarrage ; vitesse par défaut et lecture continue sont persistées. |
| **US-12** | La page *À propos* présente le manifeste, les 3 engagements (*Aucun compte*, *Aucune publicité*, *Aucun classement social*) et la version dynamique du package. |
| **US-13** | Couper le réseau sans cache affiche *Erreur réseau* + *Réessayer* ; avec cache, *Consulter le catalogue hors-ligne* ouvre les données en cache ; une URL audio en échec affiche la bannière *Audio momentanément indisponible* + *Réessayer*. |
| **US-14** | `noema-publish publish` rejette tout fichier audio/image invalide ou métadonnée incomplète, normalise l'audio via FFmpeg, génère la couverture optimisée, stocke les fichiers et met à jour le catalogue de manière atomique. |
