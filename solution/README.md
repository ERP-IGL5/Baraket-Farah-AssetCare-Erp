# Solution Power Platform

`AssetCare_1_0_0_2.zip` : solution **AssetCare** version 1.0.0.2, exportée de l'environnement `ERP`. C'est la version de référence du projet.

## Contenu

| Élément | Détail |
|---|---|
| Application canevas | AssetCare (`.msapp`) |
| Flux cloud | `AssetCareApprobation`, `AssetCareNotification`, `AssetCareRelance` |
| Processus classiques | *Motif de refus obligatoire*, *Compte rendu et coût obligatoires* |
| Tables Dataverse | Users, Assets, Tickets, Interventions, Journal (préfixe `crcf0_`) |

## Importer

1. Sur [make.powerapps.com](https://make.powerapps.com), choisir l'environnement cible (avec Dataverse).
2. *Solutions → Importer une solution* → sélectionner le `.zip`.
3. Valider les connexions proposées : Dataverse, Office 365 Outlook, Approbations.
4. Activer les trois flux, puis charger les données de démonstration ([`../powerapps/`](../powerapps/)).

Le flux planifié `AssetCareRelance` exige une licence Power Automate **Premium**.
