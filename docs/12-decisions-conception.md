# AssetCare — Décisions de conception et de réalisation (V1.0)

> **Statut : version 1.0.** Les §1 à §8 sont l'**historique de la conception V0.3–V0.4**, quand la cible était Dynamics NAV 2018 : ils sont conservés pour la traçabilité. La cible NAV a été abandonnée au profit de **Dynamics 365 en cloud / Dataverse** (D11, puis **D18** au §10). Les mentions de NAV, de Codeunit ou de triggers dans les §1 à §8 ne décrivent donc **pas** la réalisation ; l'équivalence est donnée dans le tableau de D18.

## 1. Règle d'or

**Toute règle métier (statuts, droits, champs obligatoires) vit dans NAV.** Power Apps et Power Automate sont des *clients* : ils affichent, déclenchent et notifient, mais ne sont jamais la barrière de sécurité.

Pourquoi : le connecteur Power Apps « Dynamics NAV » fait des opérations **create / get / update / delete sur des lignes de tables** (pas d'appel de Codeunit), s'authentifie par identifiant + mot de passe, et ses 3 déclencheurs sont dépréciés ([doc Microsoft](https://learn.microsoft.com/en-us/connectors/dynamicsnavision/)). Les **triggers de table NAV** (`OnInsert`, `OnModify`, `OnDelete`) s'exécutent quel que soit le chemin d'écriture : Power Apps, flux, ou appel OData direct. Ils appellent tous le même Codeunit `AssetCare Workflow` : un seul endroit à tester et à défendre.

## 2. Décisions

| # | Décision | Justification / conséquence |
|---|---|---|
| **D1** | Contrôles (machine d'états, droits, motif obligatoire) dans les triggers de table → `AssetCare Workflow.CheckTransition(ancien, nouveau, utilisateur)` | Valable pour tous les clients ; corrige la contradiction « ne pas faire confiance au client » vs connecteur CRUD |
| **D2** | **Identité — Plan A** : une connexion NAV *par utilisateur* (un compte NAV par rôle de démo). NAV déduit l'identité de `USERID()`, **jamais d'un champ envoyé par l'app** | Les permissions NAV s'appliquent pour de vrai ; démontre aussi « rôles et permissions ». Le mot de passe est saisi par l'utilisateur à la 1ʳᵉ ouverture, jamais stocké dans l'app ni le dépôt |
| **D2-bis** | **Plan B** (si H2 échoue) : connexion de service unique ; toute opération passe par un flux qui lit l'identité de l'appelant dans le contexte du déclencheur Power Apps | Plus faible : l'identité vient de la plateforme et non de NAV. Limite à documenter dans le rapport |
| **D3** | Lecture filtrée par utilisateur : les pages publiées filtrent dans `OnOpenPage` (`FilterGroup(2)`) d'après `AssetCare User Setup` | Un filtre posé dans un groupe protégé n'est pas écrasé par le client — **à prouver** (H3, SEC-T02) |
| **D4** | **Approbation = un seul mécanisme : le Flux 1** (action *Approvals*, Teams/Outlook). L'écran Power Apps du responsable est en **consultation** de la liste « À valider » + relance du flux ; il ne décide pas | Supprime l'ambiguïté app/flux. La décision est écrite dans NAV par le compte `SVC-FLOW` ; le trigger refuse toute approbation/refus venant d'un autre compte |
| **D5** | **Affectation** = action du responsable dans Power Apps (connexion personnelle). Le trigger vérifie : rôle `RESPONSABLE_IT`, statut `Approuvé`, technicien actif de rôle `TECHNICIEN` | Pas besoin de flux ; contrôle côté NAV |
| **D6** | Notification (Flux 2) et relance (Flux 3) **sans déclencheur NAV** : Flux 2 lancé depuis Power Apps / Flux 1, Flux 3 planifié | Les déclencheurs NAV sont dépréciés |
| **D7** | **Journal unique** `AssetCare Ticket Log` : changements de statut **et** notifications/relances/erreurs (champ `EventType`) | Rend RG12 (anti-doublon) et T08 (« journalisée ») réalisables sans champ supplémentaire sur le ticket |
| **D8** | **Table `AssetCare User Setup`** : fait le lien utilisateur NAV ↔ e-mail Microsoft 365 ↔ rôle. Aucun mot de passe | Répond à la question ouverte « comment représenter les utilisateurs » ; sert aux flux (qui notifier) et aux contrôles |
| **D9** | **Périmètre MVP** : seul l'employé crée des tickets (l'option « responsable/technicien » est retirée) ; pas de pièces jointes ; pas de Dataverse/SharePoint | Simplifie droits, jeu de données et tests |
| **D10** | **État de l'équipement** : `Actif` ↔ `En réparation` ; passe à `En réparation` quand le ticket devient `En cours`, retourne à `Actif` à la clôture | La panne a un effet visible et testable |

## 3. Hypothèses à prouver (POC — Issue 06)

| # | Hypothèse | Test de preuve | Si faux |
|---|---|---|---|
| **H1** | Une page NAV publiée en OData est lisible/modifiable via le connecteur | Lire puis modifier une ligne depuis Power Apps | Connecteur personnalisé ou appel HTTP (Premium) |
| **H2** | Deux utilisateurs avec deux connexions différentes sont vus comme deux `USERID()` distincts | Écrire `USERID()` dans le journal depuis 2 comptes | **Plan B** (D2-bis) |
| **H3** | Le filtre `OnOpenPage` n'est pas contournable par `$filter` OData | EMP-002 tente de lire TCK-012 d'EMP-001 | *Security Filter* dans le jeu de permissions, ou une page par rôle |
| **H4** | Un `PATCH` direct sur `Status` hors règles est refusé par le trigger | Appel OData direct (Postman) | Déplacer le contrôle dans `OnValidate` |
| **H5** | Un flux écrit dans NAV avec `SVC-FLOW` ; *run after* se déclenche sur échec | Provoquer une erreur NAV volontaire | Revoir la connexion du flux |
| **H6** | Licences Premium disponibles pour Power Apps / Power Automate (essai ou tenant école) | Ouvrir l'app et exécuter un flux avec le connecteur NAV | Demander une licence à l'enseignant |
| **H7** | 100 appels / 60 s / connexion (limite du connecteur) suffisent | Éviter les `ForAll(Patch)` ; filtrer côté serveur | Regrouper les appels |

**Critère de sortie du POC :** H1 à H5 prouvées (ou plan de repli retenu et écrit), preuves en captures dans `docs/poc/`.

## 4. Spécification des trois flux

### Flux 1 — Approbation (déclenché depuis Power Apps)
Entrée : `TicketID`.
1. Initialiser `varErreur` (texte) et `varApprobateurs` (texte).
2. Lire le ticket dans NAV. **Condition** : statut = `En attente d'approbation`, sinon terminer en échec (revalidation, SEC-07).
3. **Boucle** *Apply to each* sur les utilisateurs de rôle `RESPONSABLE_IT` (User Setup) : concaténer leurs e-mails dans `varApprobateurs`.
4. *Start and wait for an approval* (premier qui répond) avec les détails du ticket.
5. **Condition** : si *Approuvé* → écrire `Approuvé` (acteur = approbateur converti en `UserID` via User Setup). Sinon, si le commentaire est vide → ne rien écrire, redemander une fois, puis échec (T04) ; sinon écrire `Refusé` + motif.
6. Lancer le Flux 2 (notifier le demandeur).
7. **Gestion d'erreurs** : étapes 2-6 dans un scope `Try` ; scope `Catch` configuré *run after* « échec / expiré / ignoré » : journaliser `EventType = Erreur`, e-mail au responsable. **Le ticket reste `En attente`** : aucune approbation n'apparaît réussie sans confirmation NAV.

### Flux 2 — Notification (déclenché depuis Power Apps ou Flux 1)
Entrées : `TicketID`, `Evenement` ∈ {Refusé, Affecté, Résolu, Clôturé}.
1. Lire le ticket et les destinataires (User Setup).
2. **Switch** sur `Evenement` : Refusé/Clôturé → demandeur ; Affecté → technicien ; Résolu → responsable.
3. **Boucle** sur les destinataires : envoyer l'e-mail (et message Teams en option), journaliser `EventType = Notification`.
4. *Run after* échec : journaliser `Erreur` sans bloquer l'écriture NAV déjà faite.

### Flux 3 — Relance planifiée (tous les jours à 08:00, fuseau Africa/Tunis)
1. Initialiser `varNbRelances = 0`.
2. Lire les tickets : statut `En attente d'approbation`, priorité `Haute`, soumis depuis plus de 24 h.
3. **Boucle** sur chaque ticket : **condition** « pas d'entrée `Relance` dans le journal pour ce ticket depuis 24 h » ; si vrai → e-mail aux responsables, journaliser `Relance`, incrémenter `varNbRelances`.
4. Après la boucle : si `varNbRelances > 0`, résumé au responsable.
5. *Run after* échec du scope principal : e-mail d'alerte à l'administrateur.
**Preuve de T08 :** exécuter deux fois de suite : 1ʳᵉ exécution = alertes envoyées, 2ᵉ = aucune (pas de doublon).

## 5. Comptes et rôles de démonstration

Les adresses `@example.invalid` des CSV restent des données **de prototype** (Power BI). Pour les flux et l'authentification, il faut de **vrais utilisateurs** dans le tenant Microsoft 365 de développement (disponibilité d'un tenant à confirmer, voir §6).

| Rôle | ID fonctionnel | Compte NAV | Compte M365 (à créer) | Jeu de permissions NAV |
|---|---|---|---|---|
| Employé 1 | EMP-001 | à créer | `emp1@<tenant>` | `ASSETCARE-EMPLOYE` |
| Employé 2 | EMP-002 | à créer | `emp2@<tenant>` | `ASSETCARE-EMPLOYE` |
| Technicien 1 | TECH-001 | à créer | `tech1@<tenant>` | `ASSETCARE-TECH` |
| Technicien 2 | TECH-002 | à créer | `tech2@<tenant>` | `ASSETCARE-TECH` |
| Responsable IT | MAN-001 | à créer | `resp1@<tenant>` | `ASSETCARE-RESP` |
| Compte de service | SVC-FLOW | à créer | — | `ASSETCARE-FLOW` (limité aux pages Ticket et Journal) |

Deux employés et deux techniciens sont nécessaires pour démontrer SEC-T02 et SEC-T03. Aucun mot de passe dans le dépôt.

## 6. Questions à faire valider par l'enseignant

1. Le sujet **AssetCare** est-il validé ?
2. ~~Quelle version : NAV 2017/2018 ou Business Central ?~~ **Réglé (26/11/2026) :** Business Central est indisponible pour le compte de l'étudiante (message « not available in this market » à l'inscription) ; l'enseignant n'a pas d'instance ; **NAV 2018 sera installé par l'étudiante** (voir §8). À faire confirmer par écrit.
3. ~~L'école fournit-elle une instance ?~~ **Réglé :** non, l'étudiante prépare la sienne.
3 bis. Si Power Apps ne peut pas joindre le NAV local (H1), quelle solution l'enseignant accepte-t-il (tunnel HTTPS / passerelle, ou Dataverse/SharePoint pour l'application avec NAV conservé pour objets, report et web service) ?
4. Date de remise et dates de suivi GitHub ?
5. Une démonstration avec plusieurs comptes distincts est-elle attendue ?

## 7. Conception validée quand…

- [ ] Sujet et version NAV confirmés par écrit (§6, questions 1-2)
- [ ] D1-D10 relues et hypothèses H1-H7 acceptées « à prouver »
- [ ] Diagrammes V0.3 relus (cas d'utilisation, activité à couloirs, ER)
- [ ] Dépôt GitHub créé, Kanban et 18 Issues en place
- [ ] Cahier des charges passé de « brouillon » à V1.0

Ensuite seulement : Issue 06 (POC) → NAV → Power Apps → flux → tests.

## 8. Environnement retenu (décision du 26/11/2026)

| Voie | Résultat |
|---|---|
| A. NAV fourni par l'école | Écartée : l'enseignant n'a pas d'accès |
| C. Business Central en cloud | Écartée : « not available in this market » pour le compte de l'étudiante ; ne pas contourner par un autre pays |
| **B. NAV 2018 installé par l'étudiante** | **Retenue** |

**Installation :** l'installation directe sur le PC (Windows 11 Famille, build 26300 — édition non listée par la page des exigences NAV 2018) a échoué : le service `Microsoft Dynamics NAV Server [DynamicsNAV110]` ne démarre pas (erreur MSI 1920, aucune cause trouvée dans les journaux ; chiffrement SQL écarté ; base `Demo Database NAV (11-0)` restaurée correctement). **Nouvelle tentative dans une machine virtuelle VirtualBox sous Windows Server 2022 Standard Evaluation (Desktop Experience)**, système listé par la page des exigences.

**Conséquences pour la conception :**
- H1 (accessibilité OData depuis Power Apps) devient le **premier test** du POC et peut faire basculer le plan : tunnel HTTPS / passerelle de données, sinon plan de repli à faire valider (question 3 bis).
- Le PC de l'étudiante n'est pas joignable par défaut depuis le cloud : prévoir l'exposition du service web de la VM.
- Le jeu de données CRONUS reste une base de démonstration : les données AssetCare sont importées depuis `scripts/generer_donnees.py`.

## 9. Décisions de réalisation (V0.5, 28/11/2026)

Prises pendant la construction de l'application et des flux. Détail : [docs/13](13-realisation-power-platform.md).

| # | Décision | Justification / conséquence |
|---|---|---|
| **D11** | **Dataverse remplace NAV comme base du prototype** (environnement `ERP`) | NAV 2018 pas encore installé avec succès ni joignable depuis le cloud (H1 non prouvée). Les objets NAV restent à livrer ; la bascule de source est prévue |
| **D12** | Liens entre tables par **identifiants fonctionnels en texte** (`TCK-`, `AST-`, `EMP-`), sans colonnes de recherche Dataverse | Même principe que les codes NAV (`No.`) : la bascule vers NAV ne réécrit pas les formules |
| **D13** | **Identité = une variable `gMoi`** (adresse Microsoft 365, sinon premier utilisateur) et formules en ligne ; mode démonstration `gModeDemo` | Les formules nommées (`App.Formulas`) ne se recalculaient pas au changement de rôle. Sécurité côté client seulement (limite documentée, docs/13 §6) |
| **D14** | Flux 1 **répond immédiatement** à Power Apps, puis attend l'approbation | Sinon l'application attend la décision humaine et échoue (502, environ 2 minutes) |
| **D15** | **Affectation équilibrée** : techniciens triés par charge, plafond de 3 tickets actifs, recommandation et bouton « au moins chargé », tickets triés par priorité | Évite de surcharger un technicien et traite les urgences d'abord |
| **D16** | Événement **Résolu** notifié aux responsables **et** au demandeur | L'employé sait que l'équipement est utilisable avant la clôture |
| **D17** | Flux 3 planifié : licence Power Automate Premium requise pour Dataverse | Licence Premium en place : le flux planifié s'exécute chaque jour |

## 10. Décisions de la version 1.0

| # | Décision | Justification / conséquence |
|---|---|---|
| **D18** | **Le projet est réalisé sur Dynamics 365 en cloud / Dataverse** (environnement `ERP`, bac à sable), et non sur Dynamics NAV 2018 | Contexte : le serveur et la licence NAV sur site n'étaient pas disponibles (installation de NAV 2018 en échec, voir §8 ; H1 jamais prouvée). D11 en faisait une solution provisoire ; D18 la rend définitive. **Décision confirmée par l'enseignant.** Chaque type d'objet NAV attendu a un équivalent (tableau ci-dessous) |
| **D19** | **L'e-mail de refus est envoyé directement dans le flux `AssetCareApprobation`**, sans appeler `AssetCareNotification` comme flux enfant | Les flux enfants sont incompatibles avec les connexions « utilisateurs en exécution seule » : erreur `ChildFlowUnsupportedForInvokerConnections`. Le flux 2 reste appelé par l'application pour Affecté, Résolu et Clôturé |

**Équivalence NAV → Dynamics 365 (D18)**

| Objet NAV prévu | Équivalent réalisé dans Dynamics 365 |
|---|---|
| Table | Table Dataverse (Users, Assets, Tickets, Interventions, Journal) |
| Page | Formulaires, vues et application pilotée par modèle *AssetCare Gestion* (et application canevas) |
| Codeunit | Règles métier Dataverse et flux Power Automate |
| Report | Modèle Word *Fiche d'intervention* et rapport Power BI |
| XMLport | Import Excel (données de démonstration) et API Web Dataverse OData v4 |

Conséquences : les hypothèses H1 à H7 (§3), propres au connecteur NAV, sont sans objet ; les jeux de permissions NAV deviennent des rôles de sécurité Dataverse ; l'identité `USERID()` devient l'utilisateur Microsoft 365 connecté. Détail : [docs/13](13-realisation-power-platform.md).

> **Note sur les exports :** la solution `AssetCare_1_0_0_2.zip` et `powerautomate/flux/AssetCareApprobation.json` contiennent encore l'action d'appel du flux enfant : ils sont antérieurs à D19. La version déployée applique D19.
