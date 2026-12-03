# Parcours utilisateurs (User Journeys)

## 1. Parcours A — Découverte et première écoute (Sanctuaire → Lecteur)

1. L'utilisateur ouvre Noema → écran *Splash* rapide (< 1,5 s) pendant le chargement initial / cache.
2. Il arrive sur le **Sanctuaire** : il découvre la *Réflexion à la une*, une citation éditoriale (*Cahiers de Noema*) et les *Écoutes récentes*.
3. Il appuie sur **Écouter l'épisode** (ou sur la carte d'un épisode → **Détails de l'épisode** → **Écouter l'épisode**).
4. La lecture démarre ; le **Lecteur audio plein écran** s'ouvre (ou le **Mini-lecteur persistant** apparaît en bas des écrans de navigation).
5. Il verrouille son téléphone : les contrôles natifs (Lecture/Pause, -15s/+30s, barre de progression, pochette) s'affichent sur l'écran de verrouillage.

## 2. Parcours B — Exploration thématique et recherche

1. Depuis la barre de navigation inférieure, l'utilisateur sélectionne **Catalogue** ou **Thèmes**.
2. Sur **Thèmes**, il choisit une discipline (ex. *Conscience & Esprit*) → redirection vers le **Catalogue** pré-filtré sur ce thème.
3. Ou depuis l'en-tête, il appuie sur l'icône loupe → **Recherche**, saisit un concept (`conscience`) et consulte les épisodes correspondants ainsi que les notions liées.
4. Si aucun épisode ne correspond, il voit l'**État vide** apaisant avec l'action *Explorer les thèmes*.

## 3. Parcours C — Reprise différée et changement de vitesse

1. L'utilisateur interrompt son écoute à `14:28`. La position et l'identifiant de l'épisode sont enregistrés localement.
2. Plus tard, il rouvre l'application : le **Mini-lecteur persistant** restaure l'épisode et sa position (`En pause · 14:28 / 42:10`).
3. Il ouvre le **Lecteur plein écran**, ajuste la vitesse à `1.25×` et reprend l'écoute.

## 4. Parcours D — Partage et personnalisation

1. Depuis la fiche épisode ou le pied du lecteur plein écran, l'utilisateur appuie sur **Partager**.
2. La feuille de partage native du système s'ouvre avec le titre, l'intervenant et le lien de l'épisode.
3. Depuis l'en-tête, il accède aux **Paramètres**, bascule entre thème sombre (*Obsidienne*) et thème clair (*Ivoire*), règle sa vitesse par défaut ou consulte **À propos de Noema**.

## 5. Parcours E — Résilience hors-ligne et erreur réseau

1. En l'absence de réseau lors du premier chargement sans cache, l'écran **Erreur réseau** s'affiche avec le bouton *Réessayer la connexion*.
2. Si un cache local du catalogue existe déjà, l'utilisateur peut choisir *Consulter le catalogue hors-ligne*.
3. Si l'audio échoue en cours de lecture, une bannière contextuelle *Audio momentanément indisponible* avec bouton *Réessayer* apparaît sans bloquer le reste de l'application.

## 6. Parcours F — Publication privée d'un épisode (Opérateur)

1. L’éditeur crée un dossier privé sous `content/inbox/`, avec `episode.yaml` ou `episode.json`, un audio et une couverture.
2. Il exécute `validate`, puis `publish --dry-run` pour vérifier les sorties sans modifier le catalogue.
3. Il lance `publish` et vérifie l’apparition de l’épisode dans l’API. Le CLI normalise l’audio et prépare la couverture avant de rendre l’épisode visible. [Guide éditorial](../../tools/publisher/README.md).
