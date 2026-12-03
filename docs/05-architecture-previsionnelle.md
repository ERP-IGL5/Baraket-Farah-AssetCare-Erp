# AssetCare — Architecture (V1.0)

> Architecture **réalisée** sur Microsoft Dynamics 365 en cloud / Dataverse (environnement `ERP`, bac à sable). La version prévisionnelle V0.3, construite autour de Dynamics NAV 2018 et de son connecteur, a été abandonnée : voir [D18](12-decisions-conception.md#10-décisions-de-la-version-10). Le nom de ce fichier est conservé pour ne pas casser les liens.

## Vue d'ensemble

```mermaid
flowchart TB
  U[Employé / Responsable IT / Technicien] --> APP[Power Apps canevas : 6 écrans]
  R[Responsable IT] --> MDA[AssetCare Gestion : application pilotée par modèle]
  APP -->|"connecteur Dataverse, identité Microsoft 365"| DV
  MDA --> DV
  APP -->|"lance Flux 1 et Flux 2"| PA[Power Automate]
  SCH[Planificateur 08:00] --> F3[Flux 3 : relance]
  PA -->|"écrit décision, journal"| DV
  F3 --> DV
  PA --> MAIL[Outlook / Teams / Approbations]
  F3 --> MAIL
  subgraph DV[Dynamics 365 / Dataverse : seule source de vérité]
    RS[Rôles de sécurité] --> TB[Tables Users / Assets / Tickets / Interventions / Journal]
    TB --> BR[Règles métier : motif de refus, compte rendu et coût]
    TB --> WD[Modèle Word : fiche d'intervention]
    TB --> API[API Web OData v4]
  end
  API -->|"Flux OData"| BI[Power BI Desktop]
```

**Principe :** ce qui doit être garanti est contrôlé **côté serveur**, dans Dataverse : les rôles de sécurité limitent la lecture et interdisent la suppression ; les règles métier de portée « Table » bloquent un refus sans motif et une intervention terminée sans compte rendu ni coût, quel que soit le client (application canevas, application de gestion ou API). Power Apps masque ce qui est inutile au rôle (confort) et applique l'ordre des transitions de statut (limite documentée en [docs/13 §10](13-realisation-power-platform.md#10-limites-et-perspectives)).

## Composants

| Composant | Rôle | Détail |
|---|---|---|
| Dataverse | données, numérotation `TCK-` / `INT-`, rôles, règles métier | [docs/13 §1-§3](13-realisation-power-platform.md#1-données-dataverse) |
| Application canevas *AssetCare* | interface des trois rôles | [docs/13 §4.1](13-realisation-power-platform.md#41-application-canevas-assetcare) |
| Application pilotée par modèle *AssetCare Gestion* | back-office : vues, formulaire Ticket à 3 onglets, Journal, modèles Word | [docs/13 §4.2](13-realisation-power-platform.md#42-application-pilotée-par-modèle-assetcare-gestion) |
| Power Automate | approbation, notification, relance | [`powerautomate/README.md`](../powerautomate/README.md) |
| API Web Dataverse (OData v4) | accès programmatique, source de Power BI | [docs/13 §7](13-realisation-power-platform.md#7-api-odata) |
| Power BI Desktop | tableau de bord du responsable IT | [docs/10](10-powerbi-tableau-de-bord.md) |

## Les 3 flux

Spécification initiale dans [12-decisions-conception.md §4](12-decisions-conception.md#4-spécification-des-trois-flux) ; réalisation dans [docs/13 §5](13-realisation-power-platform.md#5-flux-power-automate).

| Flux | Déclencheur | Exigence couverte |
|---|---|---|
| 1 — `AssetCareApprobation` | Power Apps (bonus « flux déclenché depuis l'app ») | Circuit de validation, condition, boucle, variables, Try/Catch (*run after*), e-mail de refus direct (D19) |
| 2 — `AssetCareNotification` | Power Apps (Affecté, Résolu, Clôturé) | E-mail, `Basculer`, boucle sur destinataires, journalisation |
| 3 — `AssetCareRelance` | Planifié, tous les jours à 08:00 | Flux planifié, anti-doublon via le Journal |

## Écrans Power Apps (6)

1. **Accueil** : rôle détecté (confort d'affichage), accès rapides.
2. **Mes équipements** : consultation ; parc complet pour le responsable.
3. **Nouveau ticket** : brouillon et soumission.
4. **Mes tickets** : liste et détail avec historique.
5. **À valider / Tous les tickets** (responsable) : consultation de la file d'approbation, affectation du technicien, clôture.
6. **Mes interventions** (technicien) : démarrer, compte rendu, coût, résoudre.

## Bonus : contrôle d'accès et analytique

- **Sécurité par utilisateur** : rôles de sécurité Dataverse et règles métier, voir [09-securite-avancee.md](09-securite-avancee.md).
- **Power BI** : connecté à Dataverse par l'API OData, voir [10-powerbi-tableau-de-bord.md](10-powerbi-tableau-de-bord.md).
