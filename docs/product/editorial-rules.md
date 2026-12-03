# Règles métier et vocabulaire

| Règle | Application actuelle |
| --- | --- |
| Écoute anonyme | L’API publique du catalogue est en lecture seule. La progression d’écoute et les préférences sont prévues sur l’appareil mobile. [ADR-010](../decisions/ADR-010-no-accounts-no-tracking-privacy-by-design.md) |
| Identité d’un épisode | Le slug est l’adresse publique stable de la fiche. Le publisher dérive l’identifiant du slug pour tout nouvel épisode et refuse un conflit de slug ou d’identifiant. |
| Visibilité | Seuls les épisodes `published` apparaissent dans les lectures publiques. La distribution locale exige une clé média référencée par un épisode publié. |
| Référentiel | Un épisode référence un thème existant. Le catalogue garantit l’unicité des identifiants dans chaque collection, des slugs de thème et des slugs d’épisode. |
| Sélection éditoriale | Au plus un épisode publié est mis en avant et une citation est active. Le Sanctuaire choisit le plus récent publié lorsque la sélection est vide. |
| Publication privée | Les deux médias sont préparés et contrôlés avant le point de visibilité dans le catalogue. Le CLI permet la création et la synchronisation du référentiel. |

Les états et invariants sont décrits dans le [modèle de domaine](../architecture/domain-model.md). Les projections envoyées au client figurent dans le [contrat API](../architecture/api-design.md).

| Terme | Sens |
| --- | --- |
| Sanctuaire | Accueil éditorial qui présente une réflexion à la une, une citation et une sélection récente. |
| Catalogue vide | État initial valide du service, avant publication ou lorsque la collection publiée est vide. |
| Thème / notion | Le thème est la discipline éditoriale utilisée comme filtre. Une notion est un mot-clé d’épisode participant à la recherche. |
| Instantané du catalogue | Ensemble cohérent des thèmes, épisodes et citations enregistré dans un fichier JSON local. |
| Clé média | Chemin relatif interne au stockage. L’API le transforme en URL absolue pour le client. |
| Requête Range | Demande HTTP de tout ou partie des octets d’un média pour permettre notamment le seek audio. |
| Simulation de publication | Préparation et validation des sorties média dans un espace temporaire sans publication de l’épisode. |
