# Revue de scalabilité

Les tests en boucle locale servent à identifier le coût du stockage JSON
et de la diffusion disque. Les chiffres ne mesurent pas la latence mobile
sur réseau réel ni la capacité d’une instance Cloud Run.

Le cache local remplace la relecture du JSON stable par une vérification
de l’identité et des métadonnées du fichier ouvert. Il garde un instantané
validé par processus. Les remplacements atomiques prennent effet dès
l’ouverture suivante. La mémoire de l’instantané croît avec le catalogue.
Le tri et le filtrage d’un catalogue, et la recherche sans résultat,
restent proportionnels au volume.

À mesurer de nouveau si le catalogue dépasse 1 000 épisodes, si la
recherche sans résultat devient une part importante du trafic, ou si le
P95 nominal des routes catalogue s’approche durablement des 150 ms
de NFR-04. Corréler les latences avec le taux de `429`, le volume des
instantanés et le working set. Une base locale indexée ou Firestore
devient pertinente si les mesures ou le déploiement multi-instance
le justifient.

| Étape cible | Condition de mise en œuvre |
|---|---|
| Firestore | Tester la parité du tri, des filtres, du cas vide et de l’indisponibilité. Préserver la visibilité éditoriale par transaction et définir la stratégie de recherche. |
| GCS direct | Valider URLs HTTPS, MIME, Range, HEAD, cohérence des clés immuables et politique de cache. Vérifier les droits lecture/écriture avec des identités séparées. |
| Cloud Run | Établir les budgets de requêtes, de mémoire et de latence avec une charge représentative. Procéder après accord explicite et conserver la maîtrise des coûts. |
| CDN, recherche avancée | Introduire ces services seulement si leur besoin est mesuré. Les médias transitent directement par le stockage objet. |
| Exploitation | Mettre en place journaux et métriques techniques, limites d’abus, sauvegardes et exercice réel de restauration avant ouverture publique. |

[Mesures actuelles](performance-review.md) ·
[Architecture de déploiement cible](../../deployment/google-cloud.md).
