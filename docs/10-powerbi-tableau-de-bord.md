# AssetCare — Bonus Power BI : conception du dashboard V0.2

> **Statut : modèle, données fictives et mesures préparés ; aucun `.pbix` n'est encore créé.** Le tableau peut être construit **hors ligne avec Power BI Desktop** à partir des CSV de `powerbi/donnees/`. Le raccordement NAV sera étudié après obtention de l'environnement.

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

| CSV fictif | Rôle Power BI | Clé |
|---|---|---|
| `utilisateurs.csv` | Référentiel pour auteur/technicien (facultatif pour les visuels initiaux) | `UserID` |
| `equipements.csv` | Dimension équipements | `AssetID` |
| `tickets.csv` | Fait tickets | `TicketID` |
| `interventions.csv` | Fait interventions | `InterventionID` |
| `historique_statuts.csv` | Historique pour analyses avancées | `EventID` |

**Relations simples conseillées :**
- `equipements[AssetID]` (1) → `tickets[AssetID]` (*) : filtre de l'équipement vers le ticket.
- `tickets[TicketID]` (1) → `interventions[TicketID]` (*) : filtre du ticket vers l'intervention.
- `tickets[TicketID]` (1) → `historique_statuts[TicketID]` (*) : analyser séparément si nécessaire.
- `utilisateurs[UserID]` (1) → `tickets[RequesterID]` (*) : relation active possible. Pour afficher les techniciens avec leurs noms, **dupliquer la dimension utilisateur** (`DimTechnicien`) et lier `DimTechnicien[UserID]` à `tickets[AssignedTechnicianID]` plutôt que créer des chemins actifs ambigus.

Toutes les relations sont proposées en **sens unique**. Prévoir une table calendrier si des analyses temporelles avancées sont demandées. Le prototype fonctionne sans calendrier grâce au champ `CreatedAt`.

## Préparer les données dans Power BI Desktop

1. Obtenir les données → **Texte/CSV** ; importer les fichiers un par un dans `powerbi/donnees/` (encodage UTF-8).
2. Dans Power Query, vérifier les types : clés et catégories = Texte ; `CreatedAt`, `SubmittedAt`, `ApprovedAt`, `StartedAt`, `FinishedAt`, `ResolvedAt`, `ClosedAt`, `ChangedAt` = Date/heure ; `CostDT` = Nombre décimal (locale adaptée).
3. Les champs vides doivent rester des **nulls** ; aucune date fictive de remplacement.
4. Appliquer les relations ci-dessus ; contrôler les ID uniques et l'intégrité référentielle.
5. Ajouter les mesures dans `powerbi/mesures_DAX.md`, puis construire les deux pages.
6. Enregistrer localement sous `powerbi/AssetCare_Analytics.pbix` **après création réelle** et ajouter des captures dans le dépôt.

## Définitions des KPI

- **Tickets créés** : tous les tickets, y compris les brouillons (à expliquer dans la soutenance).
- **Tickets terminés** : tickets de statut `Résolu` ou `Clôturé` ; les refus ne sont pas des réparations réussies.
- **Taux de résolution** = tickets terminés / tickets créés (des filtres changent cette proportion).
- **Coût des interventions** = somme de `CostDT` des interventions **terminées**.
- **Délai moyen de résolution** = moyenne des durées de `CreatedAt` à `ResolvedAt` parmi les tickets résolus/clôturés ; ce n'est **pas** un temps de travail technicien.

## Connexion future à NAV

Une fois l'environnement disponible, vérifier la publication OData des équipements, tickets et interventions, le type d'authentification, le schéma exposé et le mode d'hébergement. Power BI possède un connecteur **Flux OData**. Une passerelle peut être nécessaire pour l'actualisation d'une source locale. Remplacer la source CSV en conservant les colonnes logiques du modèle, sans contourner les permissions NAV.

**Limites :** aucun accès NAV ne permet aujourd'hui de confirmer la compatibilité des schémas, l'actualisation ou la disponibilité des droits/licences. Les CSV ne sont pas synchronisés avec NAV.

### Sources Microsoft (documentation officielle)

- https://learn.microsoft.com/en-us/power-query/connectors/odata-feed
- https://learn.microsoft.com/en-us/power-bi/connect-data/refresh-desktop-file-onedrive
- https://learn.microsoft.com/en-us/connectors/dynamicsnavision/
