# Diagrammes

Les **images** (PNG, SVG) sont à la racine de ce dossier : ce sont elles qu'affichent les documents de `docs/`. Les fichiers **éditables** sont dans [`sources/`](sources/), rangés par outil.

## Images

| Image | Diagramme | Utilisée dans |
|---|---|---|
| `cas-utilisation.png` | cas d'utilisation (Graphviz) | [02](../02-cas-utilisation.md) |
| `cas-utilisation-drawio.png` | cas d'utilisation (draw.io) | — |
| `processus-activite.png` / `.svg` | activité à couloirs, V0.3 (cible NAV) | [03](../03-processus-metier.md) |
| `processus-activite-v05.png` | activité à couloirs, V0.5 (Power Automate + Dataverse) | — |
| `modele-donnees.png` | modèle de données | [04](../04-modele-donnees.md) |

## Sources

| Dossier | Outil | Fichiers |
|---|---|---|
| [`sources/plantuml/`](sources/plantuml/) | [PlantUML](https://plantuml.com) | cas d'utilisation |
| [`sources/drawio/`](sources/drawio/) | [draw.io](https://app.diagrams.net) ou l'extension VS Code *Draw.io Integration* | cas d'utilisation |
| [`sources/graphviz/`](sources/graphviz/) | Graphviz (`dot -Tpng fichier.dot -o fichier.png`) | cas d'utilisation, modèle de données, processus |
| [`sources/excalidraw/`](sources/excalidraw/) | [Excalidraw](https://excalidraw.com) | architecture, cas d'utilisation, cycle de vie, flux 1 à 3, modèle de données, processus, croquis du problème |

Après modification d'une source, réexporter l'image à la racine sous le **même nom** pour que les liens des documents restent valides.
