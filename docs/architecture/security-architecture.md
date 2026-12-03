# Architecture de sécurité

## 1. Surface d'attaque réduite par conception

- **Aucun compte utilisateur / aucune PII** : élimine les risques de vol de session, d'escalade de privilèges utilisateur, de fuite de mots de passe ou de conformité lourde sur données personnelles.
- **API strictement en lecture seule (`GET` et `HEAD` média)** : impossible de modifier le catalogue ou d'injecter du contenu via l'API publique.

## 2. Mesures par couche

| Couche | Contrôles appliqués |
| :--- | :--- |
| **API FastAPI** | Validation stricte Pydantic (longueur max `q <= 100`, `limit <= 50`), CORS restreint, headers (`X-Content-Type-Options: nosniff`, `X-Frame-Options: DENY`), rate limiting basique, aucun traceback exposé |
| **Stockage local `/media` (dev)** | Clé autorisée par un épisode publié, résolution sous la racine, rejet des alias par lien ou jonction et contrôle de signature selon le format |
| **CLI `tools/publisher`** | Exécution `ffmpeg`/`ffprobe` avec `shell=False` et timeouts explicites ; vérification magic bytes audio/image ; suppression EXIF des couvertures ; limites de taille |
| **Transport & Cloud (cible)** | HTTPS TLS 1.2+ obligatoire en prod ; Cloud Run non privilégié (compte de service dédié lecture seule sur Firestore) ; secrets dans Secret Manager ; règles Firestore bloquant tout accès client direct non autorisé |
| **Mobile Flutter (cible)** | Validation URL (`https://` en prod), désactivation du trafic clair (`usesCleartextTraffic=false` en release Android / ATS strict iOS), certificat & obfuscation ProGuard/R8 en release |

Le quota local couvre les lectures catalogue par processus, sans collecte
d’identifiants client. Il renvoie `429` avec `Retry-After`. La protection
réseau distribuée reste à définir en phase 07. Les routes de distribution sur disque et la documentation interactive
sont activées en modes local et test.
Les détails du paramétrage sont décrits dans le [guide backend](../../backend/README.md).
