# AssetCare — Diagramme des cas d’utilisation (V0.3)

Le diagramme UML formel est disponible dans [`diagrammes/sources/plantuml/cas-utilisation.puml`](diagrammes/sources/plantuml/cas-utilisation.puml) (version draw.io : [`sources/drawio/`](diagrammes/sources/drawio/cas-utilisation.drawio)). Voici une vue simplifiée directement affichable dans GitHub :

```mermaid
flowchart LR
  E[👤 Employé] --> UC1([Consulter ses équipements])
  E --> UC2([Gérer ses brouillons])
  E --> UC3([Soumettre et suivre un ticket])
  UC3 -. include .-> UC11([Choisir un équipement])
  R[👤 Responsable IT] --> UC4([Traiter une demande])
  UC12([Refuser avec motif]) -. extend .-> UC4
  R --> UC5([Affecter un technicien])
  R --> UC6([Gérer les équipements])
  R --> UC7([Clôturer un ticket])
  R --> UC13([Consulter le rapport])
  T[👤 Technicien] --> UC8([Consulter ses tickets affectés])
  T --> UC9([Documenter l'intervention])
  S[⚙️ Power Automate] --> UC10([Notifier])
  S --> UC14([Relancer])
```

**Note :** cette vue est un schéma des fonctions et non un export UML strict ; le fichier PlantUML constitue la source UML.

![Diagramme de cas d'utilisation](diagrammes/cas-utilisation.png)
