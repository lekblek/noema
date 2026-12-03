# User Stories (MVP)

## Découverte & Catalogue

- **US-01** : En tant qu'auditeur, je veux accéder directement à l'accueil *Sanctuaire* sans créer de compte afin de découvrir la réflexion à la une et les écoutes récentes immédiatement.
- **US-02** : En tant qu'auditeur, je veux parcourir le *Catalogue* et filtrer les épisodes par thème afin de trouver rapidement une réflexion correspondant à ma discipline d'intérêt.
- **US-03** : En tant qu'auditeur, je veux explorer l'écran *Thèmes & Sujets* et toucher une catégorie pour voir uniquement ses épisodes dans le catalogue.
- **US-04** : En tant qu'auditeur, je veux rechercher un épisode par mot-clé, intervenant ou notion philosophique, et obtenir un état clair si aucun résultat n'est trouvé.
- **US-05** : En tant qu'auditeur, je veux consulter la fiche détaillée d'un épisode (argument philosophique, intervenant, questions abordées, durée) avant de décider de l'écouter.

## Lecture Audio & Persistance

- **US-06** : En tant qu'auditeur, je veux contrôler la lecture depuis un lecteur plein écran (Play/Pause, seekbar, `-15s`, `+30s`, vitesse `0.8×`–`2.0×`) pour adapter l'écoute à mon rythme de réflexion.
- **US-07** : En tant qu'auditeur, je veux disposer d'un mini-lecteur persistant tout en naviguant entre *Sanctuaire*, *Catalogue*, *Thèmes* et *Recherche* afin de garder le contrôle sans interrompre mon écoute.
- **US-08** : En tant qu'auditeur, je veux que l'audio continue en arrière-plan et soit pilotable depuis l'écran verrouillé et la notification système afin d'écouter en marchant ou téléphone en poche.
- **US-09** : En tant qu'auditeur, je veux que ma progression d'écoute soit sauvegardée localement par épisode afin de reprendre exactement où je me suis arrêté lors de ma prochaine session.
- **US-10** : En tant qu'auditeur, je veux partager un épisode avec un proche via la feuille de partage native de mon téléphone.

## Apparence, Paramètres & Résilience

- **US-11** : En tant qu'auditeur, je veux basculer entre le thème sombre (*Obsidienne*) et le thème clair (*Ivoire*) et régler ma vitesse par défaut et le comportement de lecture continue dans les *Paramètres*.
- **US-12** : En tant qu'auditeur, je veux comprendre la philosophie de l'application et ses engagements de confidentialité sur la page *À propos*.
- **US-13** : En tant qu'auditeur, je veux voir des états clairs et apaisants lors du chargement, d'une coupure réseau (avec accès au catalogue déjà en cache) ou d'une erreur audio avec option de réessai.

## Publication & Exploitation

- **US-14** : En tant qu'éditeur Noema, je veux publier un épisode (audio + couverture + métadonnées) via un outil CLI Python simple qui vérifie, normalise et dépose les fichiers sans étape manuelle fragile.
