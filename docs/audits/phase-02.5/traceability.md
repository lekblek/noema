# Matrice de traçabilité

Statuts retenus pour les phases 00 à 02. « Validé local » désigne une preuve
exécutée dans la configuration d’audit. Les UI, les appareils et le cloud
sont rattachés à leurs jalons.

| Exigence / règle | ADR | Implémentation / entrée | Tests ou preuve | Statut |
|---|---|---|---|---|
| P00-T01 et NFR-05 à 08, actifs locaux et cibles accessibles | 008 | `design/stitch/`, jetons et spécifications | Inventaire et contrastes dans la [revue documentaire](documentation-review.md) | Conception revue, rendu P03 |
| P00-T02 à T05, monorepo, MVP privé et sans compte | 001, 005, 009, 010 | `AGENTS.md`, dossiers produit, C4 et guides locaux | [Architecture](architecture-review.md), [sécurité](security-review.md) | Gouvernance revue |
| FR-02, FR-03, FR-04 et FR-06, épisodes publiés seulement et tri stable | 005, 010 | `app/catalog/`, `/v1/sanctuary`, `/v1/episodes`, `/v1/themes` | `test_api_v1.py`, recette réelle | Validé local pour l’API, UI P04 |
| FR-05, casse, accents et recherche bornée | 005 | `CatalogService.search`, `/v1/search` | `test_api_v1.py`, recette et benchmark sans résultat | Validé local |
| FR-17, contrat versionné, validation, sondes et revalidation | 005, 010 | `app/main.py`, `/health/`, `/v1/`, `openapi.json` | `test_api_v1.py`, `test_errors.py`, extraction de roue | Validé local |
| NFR-03 et NFR-04, Range et latence | 003, 006 | `app/media/`, `/media/{path}`, couche catalogue | `test_media_range.py`, [benchmarks](performance-review.md), recette | Validé serveur local, lecture native P05 |
| NFR-10 et FR-18, validation et intégrité de publication | 005, 007 | `publisher.validator`, `publisher.pipeline`, `validate`, `publish`, `seed-themes` | `test_validator.py`, `test_publish_e2e.py`, recette | Validé local |
| P02-T03, sorties normalisées | 007 | `audio_processor.py`, `image_processor.py` | `test_media_processing.py`, analyse média réelle | Validé sur des sources synthétiques |
| NFR-11 et NFR-12, confidentialité et entrées bornées | 010, 005, 007 | Routes de lecture, logs, ports médias, CLI | [Sécurité](security-review.md), contrôles statiques et audits | Validé local avec réserves d’exploitation |
| NFR-13 et P02-T05, autonomie locale et démo | 001, 005, 007 | `noema-demo`, `data/seed/`, Windows et Linux | [Preuves de validation](validation-evidence.md) | Validé backend et CLI, client futur |
| FR-01, FR-07 à FR-16 et NFR-01, NFR-02, NFR-09 et NFR-14 | 002, 003, 004, 008, 010 | Interfaces et comportement mobile cibles | [Passation Flutter](../../development/phase-03-handoff.md) | Prévu P03 à P06 |
