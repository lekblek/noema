# Catalogue de démonstration

Ce référentiel comprend quatre thèmes, une citation originale de Noema et
cinq épisodes fictifs aux titres inspirés des références éditoriales Stitch.
Les résumés, arguments et questions sont originaux. Les voix d’intervenants
ne sont pas utilisées. Chaque média audio est une sinusoïde synthétique
de douze secondes et chaque couverture est dessinée avec Pillow dans la
palette Noema.

Depuis la racine, exécuter `uv run --project tools/publisher noema-demo`.
La commande génère les sources dans un nouveau dossier temporaire, puis les
publie en passant par le CLI local. Elle affiche les chemins du catalogue
et des médias à transmettre au backend. Un `--output` explicite doit
désigner un répertoire encore inexistant.

Les sources binaires sont reproductibles et restent dans le dossier de
démonstration. Utiliser un autre emplacement de catalogue et de médias pour
les podcasts réels. [Guide de publication](../../tools/publisher/README.md).
