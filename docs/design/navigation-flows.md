# Flux de navigation (GoRouter)

## 1. Carte des routes

```mermaid
flowchart TD
    Splash["/splash"] --> Sanctuary["/sanctuary (Shell Tab 0)"]
    Sanctuary --> Catalogue["/catalogue (Shell Tab 1)"]
    Sanctuary --> Themes["/themes (Shell Tab 2)"]
    Themes -->|"?theme=slug"| Catalogue
    Sanctuary --> Search["/search"]
    Catalogue --> Search
    Themes --> Search
    Sanctuary --> Settings["/settings"]
    Catalogue --> Settings
    Themes --> Settings
    Settings --> About["/settings/about"]
    Sanctuary --> Details["/episodes/:slug"]
    Catalogue --> Details
    Search --> Details
    Sanctuary -->|"Mini-lecteur / Écouter"| Player["/player (Modal vertical)"]
    Details -->|"Écouter l'épisode"| Player
    Player -->|"Notes"| Details
```

## 2. Règles de navigation

- **ShellRoute / StatefulShellRoute** : maintient l'état de défilement et le mini-lecteur persistant entre les 3 onglets (*Sanctuaire*, *Catalogue*, *Thèmes*).
- **Route `/player`** : présentée avec transition verticale (`surfaceEnter = 300ms` depuis le bas) et fermée via `keyboard_arrow_down` ou geste de glissement vers le bas.
- **Deep linking** : les liens partagés pointent vers `/episodes/:slug` afin d'ouvrir directement la fiche épisode (avec fallback vers `/catalogue` si introuvable).
- **Bouton retour Android** : depuis `/catalogue` ou `/themes`, revient vers `/sanctuary` ou quitte proprement selon les conventions plateforme ; depuis `/player`, réduit vers l'écran précédent sans interrompre l'audio.
