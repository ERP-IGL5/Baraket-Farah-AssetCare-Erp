# Dynamics NAV — dossier historique

Ce dossier était prévu pour les objets **Microsoft Dynamics NAV 2018** (tables, pages, Report, publication OData).

**Il reste vide, et c'est voulu :** tout le projet a été réalisé dans **Microsoft Dynamics 365 en cloud** (Dataverse, environnement `ERP`), avec Power Apps, Power Automate et Power BI. Le serveur et la licence NAV sur site n'étaient pas disponibles ; ce choix a été confirmé par l'enseignant (décision [D18](../docs/12-decisions-conception.md#10-décisions-de-la-version-10)).

| Objet NAV prévu | Réalisé dans Dynamics 365 |
|---|---|
| Tables | Tables Dataverse |
| Pages | Formulaires, vues et application *AssetCare Gestion* |
| Codeunit | Règles métier et flux Power Automate |
| Report | Modèle Word et Power BI |
| XMLport | Import Excel et API OData v4 |

La version de référence est la solution exportée dans [`../solution/`](../solution/). Détail de la réalisation : [docs/13](../docs/13-realisation-power-platform.md).
