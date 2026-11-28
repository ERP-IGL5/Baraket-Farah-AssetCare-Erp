# AssetCare — Processus métier et transitions (V0.3)

## Diagramme d’activité multi-acteurs

```mermaid
flowchart TB
  subgraph E[Employé]
    A[Choisir équipement et rédiger ticket] --> B[Soumettre le ticket]
  end
  subgraph P[Power Automate / NAV]
    C[Enregistrer : attente d'approbation]
    D[Notifier le responsable / demander l'approbation]
    G[Enregistrer la décision et notifier]
    K[Notifier le technicien]
    N[Notifier l'employé]
  end
  subgraph R[Responsable IT]
    F{Approuver ?}
    H[Affecter un technicien]
    M[Contrôler et clôturer]
  end
  subgraph T[Technicien]
    L[Prendre en charge et effectuer réparation]
    L2[Saisir compte rendu et résoudre]
  end
  B --> C --> D --> F
  F -- Non --> G --> X([Fin : refusé avec motif])
  F -- Oui --> H --> K --> L --> L2 --> M --> N --> Z([Fin : clôturé])
```

![Diagramme d'activité à couloirs](diagrammes/processus-activite.png)

Source éditable : [`processus-activite.svg`](diagrammes/processus-activite.svg). C'est un diagramme d'activité à couloirs (UML), pas un export BPMN 2.0.

## Machine à états des tickets

```mermaid
stateDiagram-v2
  [*] --> Brouillon
  Brouillon --> EnAttente: soumettre
  EnAttente --> Refuse: refuser + motif
  EnAttente --> Approuve: approuver
  Approuve --> Affecte: affecter technicien
  Affecte --> EnCours: démarrer
  EnCours --> Resolu: rapport de réparation
  Resolu --> Cloture: vérifier et clôturer
  Refuse --> [*]
  Cloture --> [*]
```

**Effet sur l'équipement (D10) :** « En réparation » quand le ticket devient *En cours*, retour à « Actif » à la *Clôture*.

## Rappel des responsabilités

- **Employé** : Brouillon → En attente d’approbation.
- **Responsable IT** : En attente → Approuvé/Refusé (décision prise dans le **Flux 1 / Approvals**, écrite dans NAV par le compte de service ; l'écran Power Apps n'est que consultatif pour cette étape) ; Approuvé → Affecté ; Résolu → Clôturé.
- **Technicien affecté** : Affecté → En cours → Résolu.
- **Power Automate** : orchestration et alertes ; **NAV** : validation finale des écritures et états métier.

> Mermaid sert ici de diagramme d’activité lisible dans GitHub. Si le professeur exige un **BPMN 2.0 formel**, produire ensuite un fichier `.bpmn` dans un modeleur (par exemple Camunda Modeler). Ne pas appeler ce diagramme un export BPMN 2.0.
