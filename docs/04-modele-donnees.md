# AssetCare — Modèle de données conceptuel / logique (V0.3)

Ce modèle est **indépendant de la version NAV** : types et liens avec les tables standard seront finalisés après le POC (Issue 06).

```mermaid
erDiagram
    UTILISATEUR ||--o{ EQUIPEMENT : "est responsable de"
    UTILISATEUR ||--o{ TICKET : "déclare (demandeur)"
    UTILISATEUR |o--o{ TICKET : "approuve (approbateur)"
    UTILISATEUR |o--o{ TICKET : "traite (technicien affecté)"
    UTILISATEUR ||--o{ INTERVENTION : "réalise"
    UTILISATEUR ||--o{ JOURNAL_TICKET : "est l'acteur de"
    EQUIPEMENT ||--o{ TICKET : "concerne"
    TICKET ||--o{ INTERVENTION : "contient"
    TICKET ||--o{ JOURNAL_TICKET : "trace"
    UTILISATEUR {
      string UserID PK "identifiant fonctionnel"
      string NavUserName "valeur de USERID()"
      string DisplayName
      string Email "compte Microsoft 365"
      string Role "EMPLOYE | TECHNICIEN | RESPONSABLE_IT | SERVICE"
      boolean Active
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
      string EventID PK
      string TicketID FK
      string ActorID FK
      string EventType "Statut | Notification | Relance | Erreur | AccesRefuse"
      string OldStatus
      string NewStatus
      datetime EventAt
      string Comment
    }
```

![Modèle de données](diagrammes/modele-donnees.png)

## Entités

| Entité | Table NAV prévue | Rôle |
|---|---|---|
| `UTILISATEUR` | `AssetCare User Setup` | Lien utilisateur NAV ↔ e-mail Microsoft 365 ↔ rôle. **Aucun mot de passe** (l'authentification reste celle de NAV) |
| `EQUIPEMENT` | `AssetCare Asset` | Référentiel du matériel |
| `TICKET` | `AssetCare Ticket` | Demande de maintenance et décisions |
| `INTERVENTION` | `AssetCare Intervention` | Travail effectué et coût (un ticket peut en avoir 0..N ; le jeu de test en a une par ticket) |
| `JOURNAL_TICKET` | `AssetCare Ticket Log` | **Journal unique** : changements de statut, notifications, relances, erreurs, accès refusés |

## Objets NAV prévus (noms provisoires)

- **6 tables** : `AssetCare Asset`, `AssetCare Ticket`, `AssetCare Intervention`, `AssetCare Ticket Log`, `AssetCare User Setup` et `AssetCare Setup` (table de paramétrage à une ligne : séries de numéros `TCK-`/`INT-`/`EQ-`, seuil de relance en heures). Cette dernière n'est pas une entité métier : elle n'apparaît donc pas dans le diagramme ER.
- **Pages** : listes et fiches (équipements, tickets, interventions) + pages publiées en Web Service, filtrées selon l'utilisateur.
- **Codeunit** `AssetCare Workflow` : `CheckTransition`, droits, effet sur l'état de l'équipement, écriture du journal. Appelé par les triggers des tables.
- **Report** `AssetCare Maintenance Summary` : tickets par période / statut / priorité et coûts.
- **4 jeux de permissions** : `ASSETCARE-EMPLOYE`, `-TECH`, `-RESP`, `-FLOW`.
- Publication OData / Web Services : à confirmer selon la version NAV.

## Contraintes et règles de cohérence

- `Ticket.AssetID` référence un équipement existant ; `Requester` a le rôle `EMPLOYE`.
- `Ticket.AssignedTechnicianID` est obligatoire dès le statut `Affecté` et référence un utilisateur de rôle `TECHNICIEN` actif.
- `Intervention.TicketID` référence un ticket au moins `Affecté`, et son technicien est celui du ticket.
- Priorité : `Basse` / `Normale` / `Haute` ; statuts : valeurs contrôlées (Option NAV).
- **État de l'équipement** (D10) : `En réparation` tant qu'un de ses tickets est `En cours`, sinon `Actif`.
- **Relance (RG12)** : un ticket n'est relancé que s'il n'existe pas d'entrée `Relance` dans son journal depuis 24 h.
- L'identité d'un acteur est déduite de `USERID()` côté NAV, jamais d'un champ transmis par le client. Voir [09-securite-avancee.md](09-securite-avancee.md).

## Extension analytique

Les champs temporels `ApprovedAt`, `AssignedAt`, `ResolvedAt`, `ClosedAt` servent aux délais de validation, d'affectation et de résolution ; ils restent vides avant l'étape correspondante (pour un ticket `Refusé`, `ApprovedAt` reste vide : la date de décision est dans le journal).

Le prototype Power BI utilise `../powerbi/donnees/` (`historique_statuts.csv` = entrées `EventType = Statut` du journal). Le montant `INTERVENTION.Cost` est exposé comme `CostDT`. La correspondance exacte avec les tables NAV sera établie après le POC.
