# Évolutions futures (Post-MVP)

Ces fonctionnalités sont volontairement exclues du MVP afin de préserver la qualité d'exécution, la sobriété et la vélocité, mais l'architecture est conçue pour ne pas les bloquer :

1. **Téléchargement hors-ligne des épisodes (V1.1)** : mise en cache locale explicite des fichiers audio avec gestion de quota disque et suppression manuelle.
2. **Transcriptions et chapitrage synchronisé (V1.2)** : ajout de marqueurs temporels (*chapters*) et de texte intégral consultable depuis la fiche épisode ou le lecteur.
3. **Minuterie de sommeil (*Sleep timer*) (V1.2)** : arrêt progressif (*fade-out*) après 15, 30, 45 min ou en fin d'épisode — très cohérent avec l'usage nocturne *Obsidienne*.
4. **Cahiers / Citations quotidiennes et flux RSS public (V1.3)** : génération automatique d'un flux RSS standard depuis le catalogue Firestore pour compatibilité universelle, et archive des fragments *Cahiers de Noema*.
5. **Version Web / Tablette grand format et CarPlay / Android Auto (V2.0)** : extension des configurations `audio_service` et mise en page multi-colonnes adaptative.
