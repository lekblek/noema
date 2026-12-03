# Mesures de performance

## Méthode

Python 3.14.10, psutil 7.2.2, Windows, Core i9-13980HX, environ 31,6 Gio
de RAM physique. Un processus Uvicorn sur boucle locale. Mesures après
la première sonde de disponibilité. Par taille, 24 requêtes par scénario
séquentiel et un mélange de 48 requêtes avec quatre accès simultanés.
Le débit de transfert est mesuré à part sur 64 Mio lus par blocs de 64 Kio.
Le fichier est un support synthétique de transport. La lecture audio
d’un média réel est vérifiée dans la recette de publication.

~~~powershell
uv run --project backend --with psutil==7.2.2 python docs/audits/phase-02.5/benchmark.py
uv run --project tools/publisher --with psutil==7.2.2 python docs/audits/phase-02.5/benchmark.py --publisher
~~~

Pour reproduire la référence, extraire `5511409` dans un dossier temporaire
et lancer le même script avec `--project <extraction>/backend`.
Les compteurs de lecture sont ceux du processus. Ils incluent les
lectures servies par le cache du système et ne représentent pas des
transferts physiques du disque. Le RSS est échantillonné sur le vrai
processus Uvicorn, y compris en présence du lanceur de venv Windows.

## Latences mesurées

P95 en millisecondes. Référence → consolidation.

| Épisodes | Taille JSON | Liste | Sanctuaire | Recherche avec succès | Recherche vide | Si-None-Match | Charge mixte ×4 | Range 1 Kio |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 100 | 80 010 o | 3,42 → 2,00 | 3,10 → 1,28 | 3,27 → 1,65 | 3,93 → 1,70 | 3,23 → 1,64 | 14,49 → 6,17 | 8,26 → 2,45 |
| 1 000 | 800 912 o | 19,70 → 1,70 | 24,09 → 2,88 | 22,03 → 1,86 | 24,70 → 7,48 | 32,22 → 1,60 | 137,64 → 16,96 | 32,11 → 2,72 |
| 10 000 | 8 027 914 o | 266,13 → 4,23 | 250,40 → 15,77 | 214,32 → 3,47 | 273,71 → 59,94 | 180,76 → 3,60 | 992,69 → 136,40 | 171,78 → 3,56 |

| Épisodes | CPU processus, s | Lectures processus, Mio | RSS pic, Mio | Débit local 64 Mio, Mio/s |
|---:|---:|---:|---:|---:|
| 100 | 0,72 → 0,50 | 85,0 → 70,2 | 60,4 → 59,9 | 380,1 → 430,7 |
| 1 000 | 4,48 → 0,69 | 218,4 → 70,2 | 71,5 → 62,2 | 258,1 → 428,6 |
| 10 000 | 37,45 → 3,05 | 1 555,5 → 70,2 | 215,7 → 81,0 | 210,1 → 435,6 |

Le budget local NFR-04 de 150 ms est tenu pour liste et Sanctuaire dans
les scénarios consolidés mesurés. La recherche sans résultat à 10 000
épisodes reste l’opération la plus coûteuse du scénario consolidé.
Une charge de production, un réseau mobile et un premier rendu Flutter
exigent d’autres mesures. Une répétition peut varier selon les processus
locaux, la chaleur du cache et le planificateur.

## Publication

Le scénario publisher mesure la génération et la publication des cinq
fixtures via un sous-processus distinct. Il inclut l’audio synthétique,
les couvertures, les passes FFmpeg, les vérifications et les écritures.
Les mesures CPU et I/O des sous-processus sont des estimations échantillonnées
à 10 ms. Le pic de RSS agrége l’arbre de processus et peut compter des
pages partagées plusieurs fois. Sur Windows avec FFmpeg 8.1.4, les cinq épisodes ont pris 4,40 s, pour environ 3,89 s CPU, 27,5 Mio lus par l’arbre de processus, un pic de RSS cumulé de 129,6 Mio et 981 815 octets publiés.
