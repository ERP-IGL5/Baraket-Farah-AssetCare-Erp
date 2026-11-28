# AssetCare — Mise en place du dépôt et du Kanban GitHub

## 0. Prérequis organisation

1. Envoyer son **identifiant GitHub** au professeur via Classroom.
2. Accepter l’invitation à l’organisation `ERP-IGL5`.
3. Créer ensuite le dépôt avec le format demandé : `baraket-farah-assetcare-erp` (convention de l'énoncé : `nom-prenom-projet-erp`).
4. Tant que l'invitation n'est pas reçue, on peut travailler en local et conserver les commits. **Le dépôt d'organisation n'est pas encore créé par ce dossier.**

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
git remote add origin https://github.com/ERP-IGL5/baraket-farah-assetcare-erp.git
git push -u origin main
```

**Ne pas** exécuter `git remote add` avant de disposer de l'adresse réelle. Si le dépôt contient déjà un README distant, réconcilier l'historique au lieu de forcer le push.

## 2. Créer le projet Kanban

Dans l'onglet `Projects` de l'organisation, si les droits le permettent, créer un projet **Board** appelé :

`Suivi du projet - AssetCare`

Configurer le champ `Status` avec **les 5 valeurs imposées** :

- 📌 Backlog
- 📝 À faire
- 🔄 En cours
- 👀 En revue
- ✅ Terminé

Avec GitHub Projects moderne, les colonnes du Board reflètent les valeurs d'un champ (souvent `Status`) ; elles ne sont pas nécessairement des « colonnes classiques » distinctes.

## 3. Étiquettes et champs

Étiquettes recommandées : `analyse`, `diagrammes`, `nav`, `powerapps`, `powerautomate`, `tests`, `documentation`, `soutenance`, `bloque-acces`, `securite`, `powerbi`, `poc`.

Champs utiles : `Priority` (Haute/Normale/Basse), `Due date` (à définir), `Status`.

## 4. Issues initiales

Copier les 18 propositions contenues dans [07-backlog-issues.md](07-backlog-issues.md) : chaque Issue doit mentionner son objectif, ses critères d'acceptation et sa date limite **réelle lorsque celle-ci sera décidée**.

- Commencer par la conception : Issues 01–04 et 18 (validation de la conception).
- Issue 06 (POC) : première tâche d'implémentation, après validation de la conception.
- Placer les tâches d'intégration nécessitant NAV et les licences dans `Backlog` ou les marquer `bloque-acces`.
- Une fois un document relu, déplacer son Issue de `En cours` à `En revue`, puis à `Terminé` après validation.

## 5. Branches et PR

Branches suggérées : `docs/cahier-des-charges`, `docs/diagrammes`, puis `feature/nav-tickets`, `feature/powerapps-employee`, `feature/flows-approval`.

Pour chaque fonctionnalité importante : branche → petit commit descriptif → Pull Request vers `main` → relecture et fusion. Pour un projet individuel, la PR sert aussi à expliquer et justifier les choix.

## 6. Points d'attention

- Ne pas déclarer une Issue « terminée » avant son acceptation et la présence de preuves.
- Ne pas publier de clés API, tokens, mots de passe ou données réelles.
- Conserver les fichiers sources de diagrammes, exports, captures et instructions d'import.
- La liste des Issues peut être préparée maintenant ; la création effective exige un dépôt et les droits GitHub.

## Mise à jour V0.2 — Bonus à planifier

Ajouter les Issues 15 (sécurité avancée), 16 (Power BI) et 17 (jeu de données test) selon `07-backlog-issues.md`. Elles ne sont **pas créées automatiquement** dans l'organisation GitHub.
