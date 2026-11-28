# AssetCare — Historique de conception V0.2

**Modifications par rapport à la V0.1 :**

1. Bonus de **sécurité avancée** ajouté : matrice d'accès, règles d'autorisation serveur, pseudo-code et tests `SEC-T01` à `SEC-T08`.
2. Bonus **Power BI** ajouté : proposition de tableau de bord en deux pages, modèle relationnel et mesures DAX.
3. Jeu de données **fictif et reproductible** préparé pour tester l'analyse Power BI avant de disposer de NAV ; ce jeu contribue également au bonus de données de test documentées.
4. Ajout d'un script Python standard pour contrôler les références et états des données fictives.
5. README, architecture, backlog et matrice des exigences mis à jour.

**Non réalisés** : fichier `.pbix`, sécurité réellement configurée dans NAV/API, tests utilisateurs intégrés, connexion OData et flux Power Automate. Tous dépendent de l'environnement.

---

# Historique de conception V0.3

Corrections issues de l'évaluation de la V0.2 :

| # | Problème relevé | Correction V0.3 |
|---|---|---|
| 4 | Identité utilisateur non garantie avec le connecteur NAV | D1-D3 : contrôles dans les triggers de table, identité = `USERID()` avec une connexion par utilisateur, plan B documenté — `docs/12`, `docs/09` |
| 5 | Contraintes du connecteur (Premium, Preview, CRUD seul, 100 appels/min, déclencheurs dépréciés) ignorées | Tableau des contraintes et conséquences — `docs/05` |
| 6 | RG12 (anti-doublon) sans support de données | Journal unique `Ticket Log` avec `EventType` (D7) — `docs/04` |
| 7 | Comptes de démo inexistants (`@example.test`) | Table `User Setup` + comptes M365/NAV à créer, 2 employés et 2 techniciens — `docs/12` §5 |
| 8 | Approbation à la fois écran et flux | D4 : le Flux 1 décide, l'écran est consultatif — `docs/03`, `docs/12` |
| 9 | Diagrammes PNG appauvris | Activité à couloirs (SVG + PNG), ER complet, cas d'utilisation avec include/extend |
| 10 | Jeu de données sans cas de relance, générateur absent, dates figées | `scripts/generer_donnees.py` (option `--ref`), 2 tickets « Haute » en retard, validateur étendu |
| 11 | Incohérences mineures | « 18 Issues », labels `securite`/`powerbi`/`poc`, création de ticket réservée à l'employé (D9), état d'équipement `En réparation` (D10) |

**Toujours non réalisé :** tout le développement. La V0.3 n'a pas été prouvée sur un environnement NAV : voir les hypothèses H1-H7.

# Historique de conception V0.4 (26/11/2026)

| Changement | Détail |
|---|---|
| Table `AssetCare Setup` ajoutée | Numérotation `TCK-`/`INT-`/`EQ-` et seuil de relance — `docs/04` |
| Environnement décidé | NAV 2018 installé par l'étudiante dans une VM Windows Server 2022 ; Business Central écarté — `docs/12` §8 |
| Questions à l'enseignant mises à jour | `docs/12` §6 (questions 2, 3 et 3 bis) |

**Toujours non prouvé :** H1 à H7. L'installation de NAV 2018 n'est pas encore réussie au moment de cette note.

# Historique V0.5 (28/11/2026) — réalisation Power Platform

| Changement | Détail |
|---|---|
| Application Power Apps réalisée | 6 écrans, design violet et or, responsive, mode démonstration — `docs/13`, `powerapps/` |
| Trois flux réalisés | Approbation, notification, relance — `powerautomate/README.md` |
| Base du prototype | Dataverse à la place de NAV (D11), identifiants en texte (D12) |
| Décisions D11 à D17 | `docs/12` §9 |
| Matrice et tests mis à jour | `docs/08`, `tests/plan-de-tests.md` |

**Toujours non réalisé :** objets NAV, Report, publication OData, sécurité avancée, `.pbix`, GitHub, rapport et vidéo.
