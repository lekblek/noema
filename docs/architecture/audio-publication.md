# Publication privée des podcasts

La publication s’exécute depuis le poste éditorial au moyen de
[`noema-publish`](../../tools/publisher/README.md). FastAPI lit le catalogue
et les médias depuis ses routes GET. L’état de publication est défini par
l’instantané du catalogue.

## Code partagé et configuration

Le publisher déclare avec `uv` une dépendance locale éditable vers
`noema-backend`. Les deux projets conservent leur environnement et leur
verrou respectifs. Le CLI importe les modèles de domaine, la configuration
locale et les adaptateurs JSON/disque depuis le même package `app`. Il
s’exécute indépendamment des routeurs et du serveur. `EpisodeInput`
rend obligatoires les données éditoriales d’`EpisodeEditorial`. Le pipeline
complète ensuite le modèle `Episode` avec les données mesurées.
[Documentation uv sur les dépendances locales](https://docs.astral.sh/uv/concepts/dependencies/#path).

Click suffit aux trois commandes éditoriales et permet de déclarer
explicitement les chemins, les options et les codes de sortie. Pydantic et
Pydantic Settings partagent le typage, PyYAML charge les documents avec le
chargeur sûr, Pillow traite la couverture et FileLock coordonne les
écritures entre processus Windows et Unix. FFmpeg et FFprobe sont les
exécutables locaux de référence.

## Validation et production des médias

- Métadonnées strictes, en UTF-8, jusqu’à 128 Kio. Les clés dupliquées,
  alias YAML et objets Python sérialisés sont rejetés. Le thème doit
  exister et un slug existant est un conflit, y compris pour un brouillon
  ou une archive. Une tentative de second épisode publié mis en avant
  est rejetée.
- L’audio source doit durer strictement plus de 10 secondes. Le conteneur
  réel doit correspondre à WAV, FLAC, MP3, M4A ou AAC. FFprobe inspecte
  le flux, puis FFmpeg décode le fichier entier avec les erreurs de lecture
  fatales. Les seules entrées FFmpeg autorisées sont les fichiers locaux.
- La normalisation EBU R128 utilise deux passes, cible −16 LUFS, un
  plafond de −1,5 dBTP et une plage cible de 11 LU. Le résultat est encodé
  en AAC-LC à 128 kbit/s cible et 44,1 kHz, en mono si la source est mono
  ou en stéréo sinon. Le CLI vérifie l’ordre des atomes `moov` et `mdat`
  pour le démarrage rapide. Après l’encodage, il mesure le fichier final
  et exige −16 LUFS ±1 LU, un true peak ≤ −1 dBTP et une LRA ≤ 13 LU.
  Le plafond de true peak n’impose pas de remonter les pics d’un signal
  peu dynamique. La durée exacte est mesurée puis arrondie à la seconde
  la plus proche dans le catalogue. [Documentation FFmpeg loudnorm](https://ffmpeg.org/ffmpeg-filters.html#loudnorm).
- La couverture doit être une image fixe valide d’au moins 600 × 600
  pixels et d’au plus 25 mégapixels. Pillow applique son orientation
  EXIF, recadre au centre et écrit un carré WebP 800 × 800 à la qualité
  85. Les données EXIF, GPS, XMP et ICC ne sont pas transférées. Les
  tailles maximales d’entrée par défaut sont 250 Mio pour l’audio et
  10 Mio pour l’image. Le délai maximal par commande média est de
  900 secondes. Ces plafonds sont configurables dans le `.env`.

## Publication et récupération

1. Le pipeline vérifie les entrées et le catalogue. Pour une validation, une publication ou une simulation, il copie l’audio et la couverture dans un espace temporaire privé avec un plafond de copie avant traitement.
2. Après validation des sorties, le CLI acquiert le verrou par catalogue
   et relit le dernier instantané. Les traitements média se font avant le
   verrou et les préconditions éditoriales sont vérifiées de nouveau sous
   verrou. La synchronisation des thèmes utilise le même verrou.
3. Le CLI écrit un journal privé à côté du catalogue. Il dépose les deux
   médias avec des clés versionnées propres à l’opération et une ouverture
   exclusive. Il synchronise les fichiers avant de remplacer atomiquement
   le catalogue. La route média publie uniquement les clés référencées par
   des épisodes publiés.
4. Si une écriture échoue, le CLI relit le catalogue. Quand l’épisode exact est déjà présent, la publication est confirmée. Sinon, le CLI supprime seulement les objets désignés par l’opération et non référencés par un épisode. Après un arrêt forcé, la prochaine commande d’écriture sous
   le même verrou réconcilie les journaux avant de modifier le catalogue.
   Un journal invalide ou associé à une autre racine média interrompt
   l’écriture pour permettre de corriger la configuration.

La simulation et la validation laissent le catalogue et le stockage média intacts. Elles écrivent uniquement leur espace temporaire de travail. La synchronisation
fusionne thèmes et citations par identifiant, valide l’instantané entier et
préserve les thèmes absents du fichier d’entrée. Une nouvelle citation
active désactive l’ancienne. Si le résultat est identique, le JSON n’est
pas réécrit.

Les processus d’écriture doivent partager le même catalogue, la même racine
média et le verrou associé, sur un stockage local de confiance. Une
interruption brutale peut laisser des répertoires de version vides ou des
fichiers temporaires `noema-publication-*` ou `noema-validation-*` hors du stockage. Il est possible
de les supprimer après avoir vérifié qu’aucune publication ne les utilise.
Une panne du volume ou une écriture externe au verrou demande une
vérification du catalogue et, si nécessaire, une restauration depuis une
sauvegarde. Les clés ne sont pas réutilisées pour remplacer des épisodes.
