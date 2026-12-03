# Revue de sécurité

## Périmètre et frontières de confiance

`Client réseau → Uvicorn/FastAPI → catalogue et médias en lecture`.
`Éditeur local → CLI privé → fichiers source → FFmpeg/Pillow → dépôt/JSON`.
Le compte du service, la racine média, le catalogue, le journal et le
répertoire temporaire constituent la zone de confiance locale. Le stockage
des préférences et de la progression d’écoute relève du futur appareil.

Références utilisées pour sélectionner les contrôles applicables. L’audit
est une revue locale ciblée de cette version.
[OWASP API Top 10 2023](https://owasp.org/API-Security/editions/2023/en/0x00-header/) ·
[OWASP ASVS 5](https://asvs.owasp.org/) ·
[STRIDE](https://learn.microsoft.com/en-us/azure/security/develop/threat-modeling-tool-threats).

| Menace STRIDE | Risque appliqué | Contrôle vérifié ou décision |
|---|---|---|
| Usurpation | Une corrélation fournie par le client peut être arbitraire | Format ASCII borné et génération de secours. Cet ID documente une requête, sans servir de preuve d’identité. |
| Altération | Métadonnées éditoriales ambiguës, publication partielle ou réécriture concurrente | Entrées typées, YAML sûr, journal, verrou, clé média immuable et remplacement atomique du JSON. |
| Répudiation | Difficulté à retrouver la cause d’une erreur | Logs corrélés sans corps ni chaînes de recherche, preuve de commit visible, journal de reprise. |
| Divulgation | Média de brouillon, fichier privé, contexte d’exception, données EXIF | Références publiées, chemins normalisés, erreurs publiques génériques et sortie WebP sans EXIF. |
| Déni de service | Recherches, lectures JSON, gros fichiers et décodeurs | Pagination et recherche bornées, quota catalogue par processus, Range natif, taille et durée d’exécution bornées à l’ingestion. La protection distribuée appartient à P07. |
| Élévation | Données sources exécutables, liens locaux ou sous-processus lancés avec arguments ambigus | Liste d’arguments, protocole fichier côté FFmpeg, contrôles de type et de format, rejet des liens et jonctions. Stockage et binaires appartiennent à un opérateur de confiance. |

Pour API4 et API8, vérifier les limites de lecture, le mode local, CORS, les
en-têtes et l’exposition du catalogue. Pour les contrôles ASVS applicables,
vérifier le traitement des fichiers, le transport en phase hébergée,
la configuration, la journalisation et la gestion des erreurs. Les
contrôles orientés compte ou paiement ne s’appliquent pas au périmètre actuel.

Une arborescence média modifiable par d’autres utilisateurs de la machine
ouvrirait une fenêtre entre la résolution du chemin validé et son ouverture
par le framework. L’écriture du volume reste réservée au publisher et à
l’opérateur. Les habilitations de production sont un critère de P07, avec
séparation des droits de lecture et de publication.

Les résultats de l’analyse statique et des audits de paquets sont dans les
[preuves de validation](validation-evidence.md). Les contrôles différés sont
dans le [registre des risques](risk-register.md).
