# Registre des risques

| ID | Risque | Probabilité | Impact | Stratégie d'atténuation |
| :--- | :--- | :--- | :--- | :--- |
| **RSK-01** | Expiration ou illégalité des URLs d'images `lh3.googleusercontent.com/aida/...` présentes dans Stitch | Certaine | Élevé | Les médias synthétiques locaux sont disponibles. Les actifs du socle Phase 03 ont une [provenance vérifiée](../audits/phase-03/asset-provenance.md). Appliquer le même contrôle aux couvertures éditoriales de phase 04 (R025-05). |
| **RSK-02** | Écarts WCAG AA des exports Stitch (contraste `#737873` en clair ~4.27:1, cibles `36px`) | Certaine | Moyen | Corriger systématiquement dans le thème Flutter (`onSurfaceVariant` / `secondary`, cibles `>= 48dp`) et vérifier par tests. [Preuves de phase 03](../audits/phase-03/validation-evidence.md), à étendre aux écrans en phase 04 et à la recette E2E en phase 06. |
| **RSK-03** | Restrictions arrière-plan Android (Android 13/14+ `FOREGROUND_SERVICE_MEDIA_PLAYBACK`) ou iOS (`Info.plist`) coupant l'audio | Moyenne | Critique | Configurer `audio_service` + `audio_session` selon la doc officielle et tester sur appareil/émulateur en veille |
| **RSK-04** | Seeking audio lent ou impossible (`just_audio` sans HTTP `Range` ou atome `moov` en fin de fichier) | Moyenne | Élevé | Encoder en `.m4a` avec `-movflags +faststart` en Phase 02 ; tester `206 Partial Content` sur `/media` en Phase 01 |
| **RSK-05** | Blocage réseau/télémétrie Flutter en environnement restreint Windows ou `ANDROID_HOME` absent | Observée | Moyen | Documenter variables Windows (`ANDROID_HOME`, `--suppress-analytics`), embarquer les polices TTF localement |
| **RSK-06** | Absence de macOS/Xcode sur le poste Windows actuel pour compiler iOS | Certaine | Élevé | Prévoir runner GitHub Actions `macos-latest` pour validation et archive iOS en Phases 07–08 |
| **RSK-07** | Dépassement de coûts cloud (egress audio via Cloud Run) | Faible | Élevé | Distribution directe depuis GCS (ADR-006), `min-instances=0`, `max-instances` borné, alertes budget GCP |
| **RSK-08** | Pollution du périmètre MVP par des fonctionnalités sociales/comptes | Faible | Moyen | Règle stricte dans `AGENTS.md` et checklist `noema-security-check` |

**R025-06** reste ouvert pour la compatibilité du mobile avec le backend, la lecture audio native, les appareils physiques et la compilation iOS. Le socle Android a sa propre recette en phase 03. Les contrôles restants sont répartis entre les phases 04, 05 et 06 dans la [passation](../development/phase-04-handoff.md).

Les risques de publication, de dépendances natives et d’exposition publique sont détaillés dans le [registre de phase 02.5](../audits/phase-02.5/risk-register.md).
