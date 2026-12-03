# État de référence

- Git `5511409` sur `main` et l’instantané local de `origin/main` au départ.
  Arbre propre au démarrage. L’inventaire de cette révision compte 180 fichiers
  suivis et un seul `AGENTS.md`. Les environnements virtuels et caches Python,
  Ruff, Pytest et de l’éditeur figurent parmi les fichiers ignorés.
- Le backend expose le catalogue de lecture, les sondes, Swagger en local et
  les médias publiés. Le CLI produit les médias et écrit un instantané JSON.
  `mobile/` et `infra/` se composent à cette révision de leurs guides de
  répertoire. Le corpus fournit 10 ADR, 13 écrans Stitch et un système de design.
- Baseline sur Windows, Python 3.14.10, FFmpeg et FFprobe 8.1, uv 0.12.19.
  Backend, 93 tests réussis. Publisher, 58 tests réussis. Les deux verrous
  synchronisent. Le support Python déclaré commence à la version 3.12.
- Intel Core i9-13980HX et 33 957 199 872 octets de mémoire physique selon
  CIM. Une seule instance Uvicorn sur la boucle locale dans les mesures.
  Ubuntu 24.04 sous WSL est disponible. Les adaptateurs cloud sont encore
  des cibles architecturales.
- Les mesures de référence ont été réalisées sur une extraction temporaire
  du commit, indépendamment des modifications d’audit.
  [Méthode et mesures](performance-review.md).
