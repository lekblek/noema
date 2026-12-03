# Environnement local de développement

Le [backend Noema](../../backend/README.md) démarre en local avec un catalogue
JSON et un stockage sur disque. La commande de lancement lit le `.env` à la
racine du dépôt. Les [données de démonstration du publisher](../../data/seed/README.md) sont
isolées dans un répertoire temporaire et contiennent de l’audio synthétique.

## Démarrage PowerShell

Depuis la racine du dépôt, ouvrir le backend sur la boucle locale.

```powershell
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
Set-Location backend
uv sync
uv run python -m app
```

Pour recharger le code automatiquement pendant le développement, utiliser
`uv run uvicorn app.main:create_app --factory --reload --host 127.0.0.1 --port 8000 --no-access-log --no-proxy-headers`.
Cette variante reçoit son adresse et son port via les options Uvicorn. Le
lanceur Python lit `BACKEND_HOST` et `BACKEND_PORT`.

## Accès depuis Android

L’adresse de l’API et celle des médias doivent toutes deux être accessibles
depuis le client. L’émulateur Android utilise
`http://10.0.2.2:8000/v1` pour l’API et le serveur est lancé avec
`$env:PUBLIC_MEDIA_BASE_URL = 'http://10.0.2.2:8000/media'`. L’alias
`10.0.2.2` cible la boucle locale de la machine hôte. Le serveur peut donc
continuer d’écouter sur `127.0.0.1`.
[Documentation de l’émulateur Android](https://developer.android.com/studio/run/emulator-networking-address).

Pour un téléphone Android physique relié en USB et autorisé par ADB, exécuter
`adb reverse tcp:8000 tcp:8000`, utiliser `http://127.0.0.1:8000/v1`
comme URL de l’API et conserver `http://127.0.0.1:8000/media` pour les médias.
[Documentation de la redirection ADB](https://developer.android.com/develop/ui/views/layout/webapps/access-local-server#set-up-reverse-port-forwarding-with-adb).

Réserver l’accès Wi-Fi aux essais qui en ont besoin. Renseigner l’IPv4 privée
du poste dans `BACKEND_HOST` et dans les deux URL, autoriser l’accès dans
le pare-feu Windows uniquement depuis le réseau privé de test et garder le
port fermé sur le routeur. La distribution et Swagger sont des services de
développement.
