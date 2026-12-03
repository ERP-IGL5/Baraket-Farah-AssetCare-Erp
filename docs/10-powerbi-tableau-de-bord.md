# AssetCare — Bonus Power BI : tableau de bord (V1.0)

> **Statut : réalisé.** Le rapport [`powerbi/AssetCare.pbix`](../powerbi/AssetCare.pbix) est construit dans **Power BI Desktop**, connecté à **Dataverse par l'API OData** (connecteur *Flux OData*, `https://org66834f3d.crm4.dynamics.com/api/data/v9.2/`). Le **service Power BI en ligne n'est pas activé** pour le tenant universitaire : pas de publication. Les CSV de `powerbi/donnees/` restent un jeu de test hors ligne.

## Objectif métier

Aider le responsable IT à connaître la charge de maintenance, les pannes récurrentes, le coût des réparations et le délai de résolution.

## Deux pages proposées

**Page 1 — Vue d'ensemble**
- KPI : nombre d'équipements, tickets créés, tickets terminés, taux de résolution, coût total des interventions terminées.
- Graphiques : tickets par statut ; tickets par priorité ; évolution mensuelle des créations ; tickets par catégorie d'équipement.
- Filtres : période de création, priorité, catégorie, emplacement.

**Page 2 — Performance de maintenance**
- KPI : durée moyenne entre création et résolution ; coûts moyens par intervention terminée.
- Graphiques : top équipements par nombre de tickets ; coûts par catégorie ; nombre de tickets par technicien affecté ; tickets en attente.
- Détails : tableau des tickets avec référence équipement, statut, responsable, dates et priorité.

## Sources

Source principale : **Dataverse, via l'API OData**. Le jeu CSV fictif garde la même structure logique et sert de test hors ligne.

| Ensemble OData (Dataverse) | CSV fictif équivalent | Rôle Power BI | Clé |
|---|---|---|---|
| `crcf0_userses` | `utilisateurs.csv` | Référentiel pour auteur/technicien (facultatif pour les visuels initiaux) | `UserID` |
| `crcf0_equipements` | `equipements.csv` | Dimension équipements | `AssetID` |
| `crcf0_tickets` | `tickets.csv` | Fait tickets | `TicketID` |
| `crcf0_interventions` | `interventions.csv` | Fait interventions | `InterventionID` |
| `crcf0_journals` | `historique_statuts.csv` | Journal (Dataverse) / historique des statuts (CSV) | `EventID` (CSV) |

**Relations simples conseillées :**
- `equipements[AssetID]` (1) → `tickets[AssetID]` (*) : filtre de l'équipement vers le ticket.
- `tickets[TicketID]` (1) → `interventions[TicketID]` (*) : filtre du ticket vers l'intervention.
- `tickets[TicketID]` (1) → `historique_statuts[TicketID]` (*) : analyser séparément si nécessaire.
- `utilisateurs[UserID]` (1) → `tickets[RequesterID]` (*) : relation active possible. Pour afficher les techniciens avec leurs noms, **dupliquer la dimension utilisateur** (`DimTechnicien`) et lier `DimTechnicien[UserID]` à `tickets[AssignedTechnicianID]` plutôt que créer des chemins actifs ambigus.

Toutes les relations sont proposées en **sens unique**. Prévoir une table calendrier si des analyses temporelles avancées sont demandées. Le prototype fonctionne sans calendrier grâce au champ `CreatedAt`.

## Préparer les données dans Power BI Desktop

1. Obtenir les données → **Flux OData** ; URL `https://org66834f3d.crm4.dynamics.com/api/data/v9.2/`, compte d'organisation. Sélectionner les ensembles du tableau ci-dessus. (Hors ligne : **Texte/CSV** sur `powerbi/donnees/`, encodage UTF-8.)
2. Dans Power Query, vérifier les types : clés et catégories = Texte ; `CreatedAt`, `SubmittedAt`, `ApprovedAt`, `StartedAt`, `FinishedAt`, `ResolvedAt`, `ClosedAt` = Date/heure (stockées en texte dans Dataverse) ; `CostDT` = Nombre décimal (locale adaptée). Noms logiques des colonnes : [docs/13 §1](13-realisation-power-platform.md#1-données-dataverse).
3. Les champs vides doivent rester des **nulls** ; aucune date fictive de remplacement.
4. Appliquer les relations ci-dessus ; contrôler les ID uniques et l'intégrité référentielle (non garantie par Dataverse, D12).
5. Ajouter les mesures de `powerbi/mesures_DAX.md`, puis construire les deux pages.
6. Le fichier est enregistré sous `powerbi/AssetCare.pbix`.

## Définitions des KPI

- **Tickets créés** : tous les tickets, y compris les brouillons (à expliquer dans la soutenance).
- **Tickets terminés** : tickets de statut `Résolu` ou `Clôturé` ; les refus ne sont pas des réparations réussies.
- **Taux de résolution** = tickets terminés / tickets créés (des filtres changent cette proportion).
- **Coût des interventions** = somme de `CostDT` des interventions **terminées**.
- **Délai moyen de résolution** = moyenne des durées de `CreatedAt` à `ResolvedAt` parmi les tickets résolus/clôturés ; ce n'est **pas** un temps de travail technicien.

## Connexion à Dataverse par OData

Le rapport lit l'**API Web Dataverse (OData v4)** de l'environnement `ERP`. L'authentification se fait avec le compte Microsoft 365 de l'utilisateur : les rôles de sécurité Dataverse de ce compte s'appliquent aux données lues. La source étant en cloud, aucune passerelle n'est nécessaire.

**Limites :** le service Power BI en ligne n'est pas activé pour le tenant universitaire, donc pas de publication ni d'actualisation planifiée : l'actualisation se fait dans Desktop. Les CSV ne sont pas synchronisés avec Dataverse.

### Sources Microsoft (documentation officielle)

- https://learn.microsoft.com/en-us/power-query/connectors/odata-feed
- https://learn.microsoft.com/en-us/power-apps/developer/data-platform/webapi/overview
