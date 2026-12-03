# AssetCare — Modèle de données conceptuel / logique (V1.0)

Ce modèle est réalisé dans **Dataverse** (Dynamics 365), sous forme de cinq tables personnalisées de préfixe `crcf0_`. Les noms logiques de toutes les colonnes sont dans [docs/13 §1](13-realisation-power-platform.md#1-données-dataverse).

```mermaid
erDiagram
    UTILISATEUR ||--o{ EQUIPEMENT : "est responsable de"
    UTILISATEUR ||--o{ TICKET : "déclare (demandeur)"
    UTILISATEUR |o--o{ TICKET : "approuve (approbateur)"
    UTILISATEUR |o--o{ TICKET : "traite (technicien affecté)"
    UTILISATEUR ||--o{ INTERVENTION : "réalise"
    EQUIPEMENT ||--o{ TICKET : "concerne"
    TICKET ||--o{ INTERVENTION : "contient"
    TICKET ||--o{ JOURNAL_TICKET : "trace"
    UTILISATEUR {
      string UserID PK "identifiant fonctionnel"
      string DisplayName
      string Email "compte Microsoft 365"
      string Role "EMPLOYE | TECHNICIEN | RESPONSABLE_IT"
    }
    EQUIPEMENT {
      string AssetID PK
      string Label
      string Category
      string Location
      string Condition "Actif | En réparation"
      string AssignedUserID FK
    }
    TICKET {
      string TicketID PK
      string AssetID FK
      string RequesterID FK
      string ApproverID FK "0..1"
      string AssignedTechnicianID FK "0..1"
      string Description
      string Priority "Basse | Normale | Haute"
      string Status
      datetime CreatedAt
      datetime SubmittedAt
      datetime ApprovedAt
      datetime AssignedAt
      datetime ResolvedAt
      datetime ClosedAt
      string RefusalReason
    }
    INTERVENTION {
      string InterventionID PK
      string TicketID FK
      string TechnicianID FK
      datetime StartedAt
      datetime FinishedAt
      string WorkSummary
      decimal Cost
    }
    JOURNAL_TICKET {
      guid JournalID PK
      string TicketID FK
      string EventType "Notification | Relance | Erreur"
      string Message
    }
```

> Le diagramme ER (image ci-dessous) date de la conception V0.3 : il porte encore les noms de tables NAV prévus (*AssetCare User Setup*, *AssetCare Ticket Log*), la relation « est l'acteur de », les colonnes `ActorID`, `OldStatus`, `NewStatus`, `EventAt` et `Comment` du journal, ainsi que `NavUserName` et `Active` pour l'utilisateur, qui n'ont pas été créés dans Dataverse. Source éditable : [`sources/graphviz/modele-donnees.dot`](diagrammes/sources/graphviz/modele-donnees.dot). La table `Journal` réalisée ne contient que `TicketID`, `EventType` et `Message` (plus les colonnes système, dont la date de création).

![Modèle de données](diagrammes/modele-donnees.png)

## Entités

| Entité | Table Dataverse (nom affiché / nom logique) | Rôle |
|---|---|---|
| `UTILISATEUR` | Users / `crcf0_users` | Lien utilisateur Microsoft 365 (e-mail) ↔ identifiant fonctionnel ↔ rôle métier. **Aucun mot de passe** (l'authentification est celle de Microsoft 365) |
| `EQUIPEMENT` | Assets / `crcf0_equipement` | Référentiel du matériel |
| `TICKET` | Tickets / `crcf0_ticket` | Demande de maintenance et décisions |
| `INTERVENTION` | Interventions / `crcf0_intervention` | Travail effectué et coût (un ticket peut en avoir 0..N ; le jeu de test en a une par ticket) |
| `JOURNAL_TICKET` | Journal / `crcf0_journal` | **Journal unique** des flux : notifications, relances, erreurs |

## Objets Dynamics 365 réalisés

- **5 tables Dataverse** : Users, Assets, Tickets, Interventions, Journal.
- **Numérotation automatique** : colonnes `TicketID` (`TCK-{SEQNUM:3}`) et `InterventionID` (`INT-{SEQNUM:3}`). Il n'y a pas de table de paramétrage : le seuil de relance (24 h) est dans le flux `AssetCareRelance`.
- **Formulaires et vues** : application pilotée par modèle *AssetCare Gestion* (vues *À valider*, *À clôturer*, *En cours d'intervention*, *Urgents en retard* ; formulaire Ticket à 3 onglets).
- **Règles métier** : *Motif de refus obligatoire* (Tickets), *Compte rendu et coût obligatoires* (Interventions).
- **Document** : modèle Word *Fiche d'intervention* ; rapport Power BI.
- **3 rôles de sécurité** : *AssetCare Employé*, *AssetCare Technicien*, *AssetCare Responsable IT*.
- **API OData v4** : API Web Dataverse, ensembles `crcf0_tickets`, `crcf0_equipements`, `crcf0_interventions`, `crcf0_userses`, `crcf0_journals`.

## Contraintes et règles de cohérence

- `Ticket.AssetID` référence un équipement existant ; `Requester` a le rôle `EMPLOYE`.
- `Ticket.AssignedTechnicianID` est obligatoire dès le statut `Affecté` et référence un utilisateur de rôle `TECHNICIEN` actif.
- `Intervention.TicketID` référence un ticket au moins `Affecté`, et son technicien est celui du ticket.
- Priorité : `Basse` / `Normale` / `Haute` ; statuts : `Brouillon`, `En attente d'approbation`, `Refusé`, `Approuvé`, `Affecté`, `En cours`, `Résolu`, `Clôturé` (colonne texte, valeurs posées par l'application et les flux).
- Ces contraintes de référence sont appliquées par l'application et les flux : les liens étant des identifiants en texte (D12), Dataverse ne les vérifie pas.
- **État de l'équipement** (D10) : `En réparation` tant qu'un de ses tickets est `En cours`, sinon `Actif` (colonne choix `crcf0_etat`).
- **Relance (RG12)** : un ticket n'est relancé que s'il n'existe pas d'entrée `Relance` dans le Journal depuis 24 h.
- L'identité d'un acteur est celle de l'utilisateur Microsoft 365 connecté ; les rôles de sécurité Dataverse limitent ce qu'il lit et modifie. Voir [09-securite-avancee.md](09-securite-avancee.md).

## Extension analytique

Les champs temporels `ApprovedAt`, `AssignedAt`, `ResolvedAt`, `ClosedAt` servent aux délais de validation, d'affectation et de résolution ; ils restent vides avant l'étape correspondante (pour un ticket `Refusé`, `ApprovedAt` reste vide). Dans Dataverse, ces dates sont des colonnes texte : Power BI les convertit en date/heure.

Le rapport Power BI lit les tables Dataverse par l'API OData ; le jeu fictif `../powerbi/donnees/` (avec `historique_statuts.csv`) reste disponible hors ligne. Le montant `INTERVENTION.Cost` est la colonne `CostDT` (`crcf0_cout`).
