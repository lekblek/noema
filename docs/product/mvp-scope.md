# Périmètre du MVP

## 1. Inclus dans le MVP (In-Scope)

| Catégorie | Fonctionnalités incluses |
| :--- | :--- |
| **Consultation publique** | Accès libre sans compte au catalogue, aux thèmes et aux épisodes |
| **Accueil éditorial (Sanctuaire)** | Épisode à la une, citation éditoriale, écoutes récentes |
| **Catalogue** | Liste complète des épisodes, filtrage par thème/discipline |
| **Thèmes et catégories** | Liste des axes philosophiques avec nombre d'épisodes et navigation filtrée |
| **Recherche** | Recherche sur titre, résumé, intervenant et notions, avec un parcours distinct de filtrage par thème |
| **Détails d'un épisode** | Pochette, numéro/durée/date, intervenant, argument philosophique, questions abordées, écoute, partage |
| **Lecteur audio complet** | Play/Pause, seekbar interactive, `-15s`, `+30s`, vitesse (`0.8×`–`2.0×`), partage, gestion d'états |
| **Mini-lecteur persistant** | Barre persistante au-dessus de la navigation inférieure sur Sanctuaire, Catalogue, Thèmes, Recherche |
| **Audio natif système** | Lecture en arrière-plan, contrôles notification/écran verrouillé (`audio_service`), interruptions (`audio_session`) |
| **Persistance locale** | Reprise locale de la progression par épisode, dernier épisode lu, préférences (thème, vitesse par défaut, lecture continue) |
| **Thèmes & Paramètres** | Thème sombre (défaut) et clair, paramètres d'écoute, page *À propos* |
| **États résilients** | Écrans/états dédiés : chargement (skeleton), recherche vide, erreur réseau (avec mode catalogue en cache), audio indisponible |
| **Publication privée** | Outil CLI Python (`tools/publisher`) avec validation, FFmpeg/FFprobe et publication vers stockage local ou GCS/Firestore |
| **Distribution médias** | Stockage objet et distribution directe des fichiers audio (avec support HTTP `Range`) et couvertures |

## 2. Strictement exclu du MVP (Out-of-Scope)

Conformément au cadrage produit, les éléments suivants **ne doivent pas** être implémentés :
- Comptes utilisateurs, inscription, connexion, OAuth, profils.
- Paiements, abonnements, achats intégrés.
- Publicité, sponsors dynamiques, SDK marketing.
- Commentaires, likes, classements, notes, fonctionnalités sociales ou communautaires.
- Publication ouverte aux utilisateurs finaux.
- Téléchargement hors-ligne massif de fichiers audio (hors évolutions post-MVP).
