# ADR-010 : Absence de comptes utilisateurs et de suivi comportemental (Privacy by Design)

- **Statut** : Acceptée
- **Date** : 2026-12-03

## Contexte
La vision de Noema (*Sanctuaire Éditorial*) exclut explicitement comptes, profils, publicités et fonctionnalités sociales.

## Décision
Concevoir l'ensemble du système sans identité utilisateur : pas d'authentification publique, pas de Firebase Analytics comportemental, pas de synchronisation cloud de la progression d'écoute (stockage local SQLite uniquement).
