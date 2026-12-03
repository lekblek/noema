# Revue d’architecture

Le code déployable en local est un monolithe FastAPI. La publication
est un programme distinct, dans un environnement `uv` distinct. Le package
`app` se partage par dépendance locale éditable. Le publisher ne passe
pas par une route d’upload. Les deux programmes réutilisent les modèles
et les adaptateurs catalogue/média.

```mermaid
flowchart LR
    E[Éditeur local] --> P[CLI privé]
    P --> T[FFmpeg et Pillow]
    P --> J[Verrou et journal]
    P --> M[Disque média]
    P --> C[Catalogue JSON]
    U[Client HTTP] --> A[FastAPI]
    A --> C
    A --> M
```

| ADR | Appréciation | Signal de réévaluation |
|---|---|---|
| 001 | Monorepo proportionné pour l’API, le CLI et le futur client | Cycles de livraison réellement indépendants ou contraintes d’accès divergentes |
| 002 | Chaîne Flutter cohérente avec navigation et état par fonctionnalité | Mesures et tests mobiles à faire en P03–P04 |
| 003 | Bibliothèques audio compatibles conceptuellement avec HTTP Range | Recette de reprise sur Android et iOS en P05–P06 |
| 004 | Persistance locale adaptée à la confidentialité | Besoin d’un cache plus riche ou dépassement d’un budget disque mobile |
| 005 | Faible nombre de ports, contrats de domaine uniques | Limites constatées du JSON ou nécessité d’un déploiement multi-instance |
| 006 | Distribution locale validable, distribution directe GCS cible | Test de Range, cache et accès en P07 |
| 007 | Publication privée et sorties mesurées reproductibles | Formats sources réels non pris en charge ou nouveau besoin éditorial |
| 008 | Reconstruction native avec correctifs d’accessibilité | Vérification des ressources et mesures natives en P03 |
| 009 | Cloud Run, Firestore et GCS restent une cible bornée par budget | Recette coûts, identités, reprise et performances en P07 |
| 010 | Absence de compte et de suivi conservée dans les interfaces publiques | Toute demande d’identité ou de collecte doit passer par une décision explicite |

Les statuts fonctionnels forment une politique éditoriale. Le publisher
actuel crée un épisode publié de slug inédit. Les brouillons ou archives
déjà présents dans un instantané sont privés. Aucune commande ne réalise
aujourd’hui une transition, un remplacement de média ou un archivage.
Le point de visibilité est documenté dans le
[pipeline de publication](../../architecture/audio-publication.md).

Les ports restent adaptés à une transition vers Firestore et GCS. Le
contrat HTTP et la règle de visibilité doivent être préservés par les
adaptateurs futurs. Voir le [C4 cible et local](../../architecture/c4-container.md)
et la [revue de scalabilité](scalability-review.md).
