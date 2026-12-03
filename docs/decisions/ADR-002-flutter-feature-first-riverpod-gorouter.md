# ADR-002 : Architecture Flutter feature-first, Riverpod, GoRouter, Dio et Freezed

- **Statut** : Acceptée
- **Date** : 2026-12-03

## Contexte
L'application mobile doit rester maintenable, testable unitairement et sans couplage fort entre écrans et accès réseau/audio.

## Décision
Adopter une structure **feature-first** (`lib/core/` + `lib/features/*`) avec **Riverpod** (injection et état réactif testable sans `BuildContext`), **GoRouter** (`StatefulShellRoute` pour les 3 onglets + mini-lecteur persistant + deep links `/episodes/:slug`), **Dio** (timeouts, intercepteurs d'erreur) et **Freezed** (modèles immuables et unions scellées d'erreurs/états).

## Alternatives écartées
- Bloc/Cubit : plus verbeux pour un MVP où Riverpod unifie déjà injection de dépendances et gestion d'état asynchrone.
- Clean Architecture multi-couches stricte par feature : surarchitecture inutile sur des écrans de consultation simple.

## Conséquences
- Chaque feature possède sa couche de présentation et son contrôleur Riverpod testable avec des `ProviderContainer` isolés.
