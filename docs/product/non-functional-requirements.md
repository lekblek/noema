# Exigences non fonctionnelles (NFR)

## 1. Performance et fluidité

- **NFR-01 — Démarrage mobile** : affichage du premier contenu utile (ou cache local) en moins de `1,5 s` après lancement à froid.
- **NFR-02 — Fluidité UI** : maintien de `60 fps` (ou fréquence native de l'écran) lors du défilement des listes et des transitions du lecteur ; aucune opération I/O synchrone sur le thread UI.
- **NFR-03 — Démarrage et saut audio** : support des requêtes HTTP `Range` (`206 Partial Content`) permettant un démarrage rapide (< `1,5 s`) et un déplacement instantané sans téléchargement intégral préalable.
- **NFR-04 — Latence API** : réponse P95 < `150 ms` sur `/v1/episodes` et `/v1/sanctuary` en conditions nominales.

## 2. Accessibilité (WCAG 2.2 AA)

- **NFR-05 — Contraste** : ratio d’au moins `4.5:1` pour le texte courant et d’au moins `3:1` pour les grands textes et les composants graphiques concernés, dans les deux thèmes. [Règles de mesure](../design/accessibility.md).
- **NFR-06 — Cibles tactiles** : surface interactive minimale de `48×48dp` pour tout bouton, puce interactive, icône d'en-tête ou contrôle du lecteur.
- **NFR-07 — Mise à l'échelle typographique** : prise en charge complète de `MediaQuery.textScalerOf(context)` jusqu'à `2.0×` sans chevauchement ni texte coupé sur les titres principaux.
- **NFR-08 — Mouvement réduit et lecteurs d'écran** : respect strict de `MediaQuery.disableAnimationsOf(context)`, étiquetage `Semantics` complet (TalkBack / VoiceOver) et double codage des états (icône + texte).

## 3. Fiabilité et résilience

- **NFR-09 — Tolérance réseau** : mise en cache locale des métadonnées du catalogue et des images (`cached_network_image`) pour permettre la consultation hors-ligne du catalogue déjà chargé.
- **NFR-10 — Intégrité des données publiées** : aucune publication partielle ; en cas d'échec du téléversement ou de validation `ffprobe`, le catalogue reste inchangé.

## 4. Sécurité et confidentialité

- **NFR-11 — Zéro donnée personnelle** : aucune collecte PII, aucun identifiant publicitaire, aucun stockage serveur de l'historique d'écoute.
- **NFR-12 — Durcissement API & CLI** : validation stricte Pydantic, protection contre l'injection de commandes/chemins, en-têtes HTTP de sécurité, aucun secret dans le dépôt.

## 5. Maintenabilité et portabilité

- **NFR-13 — Exécution locale autonome** : backend, publisher CLI et application mobile exécutables sans compte GCP ni connexion cloud.
- **NFR-14 — Compatibilité plateformes** : Android (API min 24 / Android 7.0+, cible API 35/36) et iOS (iOS 15.0+).
