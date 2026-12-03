# AssetCare Power BI — tableau de bord connecté à Dataverse

Le rapport est **connecté à Dataverse (Dynamics 365) par l'API OData** : Power BI Desktop lit les tables AssetCare via le connecteur **Flux OData**, sur l'API Web Dataverse v9.2.

## Contenu

- `AssetCare.pbix` — tableau de bord Power BI Desktop, source Dataverse par OData.
- `donnees/` — 5 fichiers CSV UTF-8 **100 % fictifs** : jeu de test hors ligne, utile sans accès à l'environnement.
- `mesures_DAX.md` — mesures de base à créer dans Power BI Desktop.
- [`../docs/10-powerbi-tableau-de-bord.md`](../docs/10-powerbi-tableau-de-bord.md) — modèle, relations, KPI et visuels.

## Connexion à Dataverse par OData

1. Dans Power BI Desktop : **Obtenir les données → Flux OData**.
2. URL : `https://org66834f3d.crm4.dynamics.com/api/data/v9.2/`
3. Authentification : **Compte d'organisation** (compte Microsoft 365 de l'environnement `ERP`). Les rôles de sécurité Dataverse de ce compte s'appliquent.
4. Sélectionner les ensembles `crcf0_equipements`, `crcf0_tickets`, `crcf0_interventions` (et `crcf0_userses`, `crcf0_journals` au besoin). Noms des colonnes : [docs/13 §1](../docs/13-realisation-power-platform.md#1-données-dataverse).
5. Dans Power Query, convertir les colonnes de date (stockées en texte dans Dataverse) en `Date/heure` et le coût en nombre décimal.
6. Créer les relations **1 à plusieurs**, sens unique : équipements → tickets par `AssetID`, tickets → interventions par `TicketID`.
7. Ajouter les mesures DAX, puis disposer les visuels.

Le **service Power BI en ligne n'est pas activé** pour le tenant universitaire : le rapport est utilisé et actualisé dans Desktop, sans publication.

## Jeu de test hors ligne (CSV)

Pour travailler sans accès à l'environnement : **Obtenir les données → Texte/CSV** sur les fichiers de `donnees/`, puis contrôler le jeu avec `python scripts/verifier_donnees.py` **depuis la racine du dépôt**. Pour les **dates nulles**, laisser les cellules vides ; ne pas utiliser `01/01/1900`.

## Sécurité

Ce rapport est destiné au responsable IT. Les données lues dépendent du rôle de sécurité Dataverse du compte connecté. Si le rapport devait être diffusé à d'autres profils, il faudrait en plus une sécurité au niveau des lignes (RLS) dans Power BI.
