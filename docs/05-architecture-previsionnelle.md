# AssetCare — Architecture prévisionnelle (V0.3)

> Décisions et hypothèses détaillées : [12-decisions-conception.md](12-decisions-conception.md). Rien ici n'est encore prouvé : le POC (Issue 06) le vérifie.

## Vue d'ensemble

```mermaid
flowchart TB
  U[Employé / Responsable IT / Technicien] --> APP[Power Apps Canvas : 6 écrans]
  APP -->|"connexion NAV par utilisateur (D2) : CRUD sur pages publiées"| NAV
  APP -->|"lance Flux 1 et Flux 2"| PA[Power Automate]
  SCH[Planificateur 08:00] --> F3[Flux 3 : relance]
  PA -->|"compte SVC-FLOW : écrit décision, journal"| NAV
  F3 --> NAV
  PA --> MAIL[Outlook / Teams]
  subgraph NAV[Dynamics NAV : seule source de vérité]
    PG[Pages Web Service filtrées par utilisateur] --> TB[Tables Asset / Ticket / Intervention / Ticket Log / User Setup]
    TB -->|"triggers OnInsert / OnModify / OnDelete"| WF[Codeunit AssetCare Workflow : statuts + droits]
    TB --> REP[Report : synthèse maintenance]
  end
  NAV -.->|"OData, bonus"| BI[Power BI]
```

**Principe (D1) :** les contrôles sont dans les triggers de table, donc valables même pour un appel OData direct. Power Apps masque ce qui est inutile au rôle (confort), NAV refuse ce qui est interdit (sécurité).

## Contraintes du connecteur « Dynamics NAV »

D'après la [documentation Microsoft](https://learn.microsoft.com/en-us/connectors/dynamicsnavision/) (vérifiée le 23/11/2026) :

| Constat | Conséquence sur la conception |
|---|---|
| Statut *Preview*, niveau **Premium** pour Power Apps et Power Automate | Licence à confirmer (H6) |
| Opérations **create/get/update/delete sur lignes de tables** uniquement | Pas d'appel de Codeunit : la logique passe par les triggers de table (D1) |
| Authentification unique : OData URL + identifiant + mot de passe + société | Connexion par utilisateur (D2) ; sinon plan B |
| NAV **2017 ou plus** | La version exacte reste à confirmer |
| 100 appels API / 60 s / connexion | Filtrer côté serveur, pas de `ForAll(Patch)` en boucle (H7) |
| 3 déclencheurs (créé / modifié / supprimé) **dépréciés** | Flux déclenchés depuis Power Apps ou planifiés (D6) |

## Les 3 flux

Spécification pas à pas dans [12-decisions-conception.md §4](12-decisions-conception.md#4-spécification-des-trois-flux).

| Flux | Déclencheur | Exigence couverte |
|---|---|---|
| 1 — Approbation | Power Apps (bonus « flux déclenché depuis l'app ») | Circuit de validation, condition, boucle, variables, *run after* |
| 2 — Notification | Power Apps / Flux 1 | E-mail/Teams, `Switch`, boucle sur destinataires |
| 3 — Relance | Planifié, tous les jours à 08:00 | Flux planifié, anti-doublon via le journal |

## Écrans Power Apps (6)

1. **Accueil** : rôle détecté (confort d'affichage), accès rapides.
2. **Mes équipements** : consultation ; catalogue complet + création/modification/suppression pour le responsable.
3. **Nouveau ticket** : brouillon (créer, modifier, supprimer) et soumission.
4. **Mes tickets** : liste et détail avec historique.
5. **À valider / Tous les tickets** (responsable) : consultation de la file d'approbation, affectation du technicien, clôture.
6. **Mes interventions** (technicien) : démarrer, compte rendu, coût, résoudre.

## Bonus : contrôle d'accès et analytique

- **Sécurité par utilisateur** : voir [09-securite-avancee.md](09-securite-avancee.md) (identité = `USERID()`, filtre `OnOpenPage`, triggers).
- **Power BI** : CSV fictifs en V0.3 ; raccordement NAV par OData ensuite. Voir [10-powerbi-tableau-de-bord.md](10-powerbi-tableau-de-bord.md).
