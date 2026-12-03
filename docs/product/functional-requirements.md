# Exigences fonctionnelles (FR)

## 1. Consultation éditoriale et découverte

- **FR-01 — Écran Splash** : afficher l'emblème Noema et la signature pendant l'initialisation locale (restauration thème, préférences, cache et dernier état d'écoute), puis rediriger vers le Sanctuaire sans blocage excessif.
- **FR-02 — Accueil éditorial (Sanctuaire)** : afficher la *Réflexion à la une*, la citation éditoriale du moment (*Cahiers de Noema*), et la liste des *Écoutes récentes* avec lien *Tout voir* vers le Catalogue.
- **FR-03 — Catalogue des épisodes** : lister tous les épisodes publiés triés par date de publication décroissante puis par slug croissant à date égale avec puces de filtrage par thème (`Tous`, puis chaque thème actif) et compteur dynamique.
- **FR-04 — Thèmes et catégories** : présenter les disciplines philosophiques avec leur titre, description courte et nombre d'épisodes ; appuyer sur un thème ouvre le Catalogue filtré sur ce thème.
- **FR-05 — Recherche** : permettre la saisie d'une requête texte (recherche API sur titre, résumé, intervenant et notions) avec compteur de résultats, bouton d'effacement rapide, notions liées cliquables et état vide si aucun résultat.
- **FR-06 — Détails d'un épisode** : afficher pochette, thème, numéro d'épisode, titre, durée, date de publication, bouton d'action principal (*Écouter l'épisode* ou *Reprendre à MM:SS*), *Argument philosophique*, intervenant, *Questions abordées* et bouton de partage.

## 2. Lecture audio et contrôles natifs

- **FR-07 — Lecteur audio plein écran** : afficher pochette, titre, numéro + intervenant, badge d'état contextuel (`En lecture`, `En pause`, `Chargement audio…`, `Audio indisponible`, `Écoute terminée`), barre de recherche temporelle interactive, temps écoulé / total en police monospace tabulaire, boutons `-15s`, `Play/Pause/Replay`, `+30s`, sélecteur de vitesse (`0.8×`, `1.0×`, `1.25×`, `1.5×`, `2.0×`) et bouton de partage.
- **FR-08 — Mini-lecteur persistant** : dès qu'un épisode est actif ou repris en mémoire locale, afficher le mini-lecteur au-dessus de la barre de navigation sur les écrans *Sanctuaire*, *Catalogue*, *Thèmes* et *Recherche*, avec pochette miniature, titre, état + progression (`En lecture · 14:28 / 42:10`), bouton Play/Pause et barre fine de progression.
- **FR-09 — Lecture en arrière-plan et contrôles système** : poursuivre la lecture lorsque l'application passe en arrière-plan ou que l'écran est verrouillé, et exposer métadonnées (titre, auteur, pochette, durée) et actions (Play/Pause, Seek, -15s/+30s) via les notifications Android et le Centre de contrôle iOS.
- **FR-10 — Gestion des interruptions audio** : mettre en pause lors d'un appel téléphonique ou du débranchement d'un casque, et gérer le *ducking* lors des annonces de navigation.
- **FR-11 — Lecture continue** : respecter le paramètre utilisateur *Lecture continue* (passer automatiquement à l'épisode suivant ou marquer une pause en fin d'épisode — désactivée par défaut conformément au design).

## 3. Persistance locale, partage et paramètres

- **FR-12 — Reprise locale de la progression** : sauvegarder localement (toutes les 5 secondes durant la lecture et à chaque pause/seek/fermeture) la position exacte et l'état d'achèvement de chaque épisode, ainsi que le dernier épisode actif.
- **FR-13 — Partage natif** : permettre le partage d'un épisode depuis *Détails de l'épisode* et *Lecteur audio* via la feuille de partage native du système.
- **FR-14 — Thèmes clair et sombre** : démarrer par défaut en thème sombre (*Obsidienne*) et permettre la bascule immédiate vers le thème clair (*Ivoire*) ou le suivi système dans *Paramètres*, avec persistance locale.
- **FR-15 — Paramètres et À propos** : permettre de configurer thème, vitesse par défaut, lecture continue, et consulter la page *À propos de Noema* (manifeste, engagements de confidentialité, version).
- **FR-16 — Gestion des états résilients** : afficher des interfaces dédiées pour le chargement (skeleton calme), l'absence de résultats, l'erreur réseau (avec option *Consulter le catalogue hors-ligne* si un cache existe) et l'indisponibilité audio.

## 4. Backend et publication privée

- **FR-17 — API REST publique versionnée** : exposer sous `/v1/` les endpoints de lecture du sanctuaire éditorial, des épisodes, des thèmes, de la recherche. Les sondes de santé sont accessibles sous `/health/`.
- **FR-18 — Outil CLI de publication privée** : permettre de valider métadonnées et fichiers sources, inspecter/normaliser l'audio avec FFmpeg/FFprobe, optimiser les couvertures, déposer les médias et ajouter un nouvel épisode au catalogue. Le remplacement éditorial d’un épisode existant reste une évolution à cadrer.
