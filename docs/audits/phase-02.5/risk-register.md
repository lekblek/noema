# Risques et dette résiduelle

| ID | Priorité | Risque, probabilité et effet | Mesure ou condition de clôture | Responsable |
|---|---|---|---|---|
| R025-01 | P1 exploitation | Le décodeur système peut précéder les correctifs amont. Faible avec les fixtures maîtrisées, importante avec un fichier non fiable. Effet possible sur le poste éditorial. | Installer ou sélectionner un binaire corrigé FFmpeg et FFprobe avant l’ingestion de sources non fiables, puis rejouer la vérification média. | Mainteneur du publisher |
| R025-02 | P2 | L’écriture du volume par un tiers local peut compromettre la résolution et la cohérence entre journal, catalogue et médias. Probabilité faible avec droits séparés. | Réserver le volume aux identités prévues, tester les permissions et exclure les écritures externes au verrou. | Exploitation P07 |
| R025-03 | P2 | Une panne volume peut invalider ensemble les médias et le JSON. Impact élevé avec un catalogue éditorial réel. | Exercice de restauration depuis sauvegarde coordonnée avant mise en service. | Édition et exploitation |
| R025-04 | P2 | Les scans de recherche sans résultat et la mémoire du snapshot grandissent avec le catalogue. Probabilité faible pour les volumes nominaux mesurés. | Répéter le benchmark aux seuils de la revue de scalabilité. | Backend |
| R025-05 | P2 chantier mobile | Les ressources Stitch temporaires ont une provenance incomplète, les fonts et les remplacements d’actifs sont à préparer. | Valider les licences et les substitutions avant l’intégration de chaque ressource. | Design et Flutter P03 |
| R025-06 | P2 chantier mobile | Les mesures sur boucle locale ne couvrent ni l’appareil réel, ni l’audio en arrière-plan, ni l’accessibilité native. | Recette Android/iOS et budget de latence aux jalons P03–P06. | Flutter |
| R025-07 | P1 avant exposition | Les quotas catalogue sont locaux au processus. Un service publiquement accessible nécessite une politique d’abus et des limites d’exploitation. | Configurer quotas, supervision, TLS et identités de service, puis valider avec charge adaptée en P07. | Exploitation P07 |
| R025-08 | P3 | Les modifications JSON externes en place, surtout sur des systèmes de fichiers sans identité fiable, affaiblissent la détection par métadonnées. | Utiliser le remplacement atomique du catalogue, sur un système de fichiers local. | Édition |
| R025-09 | P3 | Les anciens dossiers temporaires d’un processus interrompu peuvent subsister. Le journal protège les objets finaux associés. | Nettoyer les seuls dossiers temporaires identifiés après vérification de l’arrêt des processus. | Édition |

Les risques marqués « exploitation » ou « avant exposition » concernent
l’usage réel ou la phase 07. Ils sont distincts du démarrage du chantier Flutter.
