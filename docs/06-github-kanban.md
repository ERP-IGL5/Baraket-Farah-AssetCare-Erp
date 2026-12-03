# AssetCare — Mise en place du dépôt et du Kanban GitHub

## 0. Prérequis organisation

1. Envoyer son **identifiant GitHub** au professeur via Classroom.
2. Accepter l’invitation à l’organisation `ERP-IGL5`.
3. Créer ensuite le dépôt dans l'organisation. **Dépôt créé :** `ERP-IGL5/Baraket-Farah-AssetCare`.

## 1. Mettre le contenu dans un dépôt

Depuis le dossier `assetcare-projet-erp/` :

```bash
git init
git add .
git commit -m "docs: init AssetCare cahier des charges et diagrammes v0.1"
```

Après création du dépôt vide dans l'organisation (et en remplaçant le nom) :

```bash
git branch -M main
git remote add origin https://github.com/ERP-IGL5/Baraket-Farah-AssetCare.git
git push -u origin main
```

Si le dépôt contient déjà un README distant, réconcilier l'historique au lieu de forcer le push.

## 2. Créer le projet Kanban

Dans l'onglet `Projects` de l'organisation, un projet **Board** a été créé ([capture](captures/github-kanban-suivi-projet.png)) :

`Suivi du projet - AssetCare`

Configurer le champ `Status` avec **les 5 valeurs imposées** :

- 📌 Backlog
- 📝 À faire
- 🔄 En cours
- 👀 En revue
- ✅ Terminé

Avec GitHub Projects moderne, les colonnes du Board reflètent les valeurs d'un champ (souvent `Status`) ; elles ne sont pas nécessairement des « colonnes classiques » distinctes.

## 3. Étiquettes et champs

Étiquettes utilisées : `analyse`, `diagrammes`, `nav`, `powerapps`, `powerautomate`, `tests`, `documentation`, `soutenance`, `bloque-acces`, `securite`, `powerbi`, `poc`. L'étiquette `nav` est restée sur les Issues qui remplacent le travail NAV initial (06, 07, 08, 15) : elle désigne désormais le volet ERP réalisé dans Dynamics 365 (D18).

Champs utiles : `Priority` (Haute/Normale/Basse), `Due date`, `Status`.

## 4. Issues

Les 18 Issues de [07-backlog-issues.md](07-backlog-issues.md) sont créées dans le dépôt, avec objectif et critères d'acceptation. Au passage en V1.0 : les 18 Issues sont terminées.

- Une fois un travail relu, son Issue passe de `En cours` à `En revue`, puis à `Terminé` après validation.

## 5. Branches et PR

Branches suggérées : `docs/cahier-des-charges`, `docs/diagrammes`, puis `feature/dataverse-tickets`, `feature/powerapps-employee`, `feature/flows-approval`.

Le travail est versionné sur `main`, un commit par groupe logique.

Pour chaque fonctionnalité importante : branche → petit commit descriptif → Pull Request vers `main` → relecture et fusion. Pour un projet individuel, la PR sert aussi à expliquer et justifier les choix.

## 6. Points d'attention

- Ne pas déclarer une Issue « terminée » avant son acceptation et la présence de preuves.
- Ne pas publier de clés API, tokens, mots de passe ou données réelles.
- Conserver les fichiers sources de diagrammes, exports, captures et instructions d'import.

## Bonus

Les Issues 15 (sécurité avancée), 16 (Power BI) et 17 (jeu de données test) sont créées et fermées ; voir [07-backlog-issues.md](07-backlog-issues.md).
