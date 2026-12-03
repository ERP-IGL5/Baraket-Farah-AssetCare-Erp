# AssetCare — Journal de réalisation Dynamics 365 / Power Platform (V1.0)

> **Statut : version 1.0.** Projet réalisé sur **Microsoft Dynamics 365 en cloud / Dataverse**, environnement `ERP` (bac à sable), avec Power Apps, Power Automate et Power BI. Choix justifié par [D18](12-decisions-conception.md#10-décisions-de-la-version-10). Version de référence : solution [`AssetCare_1_0_0_2.zip`](../solution/).

## 1. Données (Dataverse)

Cinq tables, créées par import du classeur [`powerapps/assetcare_donnees_demo.xlsx`](../powerapps/assetcare_donnees_demo.xlsx), plus la table `Journal`. Préfixe d'éditeur : `crcf0_`.

| Table (nom affiché) | Nom logique | Ensemble OData | Rôle |
|---|---|---|---|
| Users | `crcf0_users` | `crcf0_userses` | Utilisateurs et rôle métier (`EMPLOYE`, `TECHNICIEN`, `RESPONSABLE_IT`) |
| Assets | `crcf0_equipement` | `crcf0_equipements` | Parc d'équipements |
| Tickets | `crcf0_ticket` | `crcf0_tickets` | Demandes et cycle de vie |
| Interventions | `crcf0_intervention` | `crcf0_interventions` | Compte rendu et coût |
| Journal | `crcf0_journal` | `crcf0_journals` | Notifications, relances et erreurs (D7) |

**Noms logiques des colonnes** (relevés dans la solution exportée, utiles dans les filtres OData des flux) :

| Table | Colonnes affichées → nom logique |
|---|---|
| Tickets | TicketID → `crcf0_identifiantduticket` ; Status → `crcf0_statut` ; Priority → `crcf0_priorite` ; Description → `crcf0_descriptiondelincident` ; AssetID → `crcf0_identifiantdelactif` ; RequesterID → `crcf0_identifiantdudemandeur` ; ApproverID → `crcf0_identifiantdelapprobateur` ; AssignedTechnicianID → `crcf0_identifiantdutechnicienassigne` ; RefusalReason → `crcf0_raisondurefus` ; CreatedAt / SubmittedAt / ApprovedAt / AssignedAt / ResolvedAt / ClosedAt → `crcf0_datedecreation` / `crcf0_datedesoumission` / `crcf0_datedapprobation` / `crcf0_datedassignation` / `crcf0_datederesolution` / `crcf0_datedecloture` ; GUID → `crcf0_ticketid` |
| Interventions | InterventionID → `crcf0_identifiantintervention` ; TicketID → `crcf0_identifiantticket` ; TechnicianID → `crcf0_identifianttechnicien` ; StartedAt → `crcf0_debutintervention` ; FinishedAt → `crcf0_finintervention` ; WorkSummary → `crcf0_resumetravaux` ; CostDT → `crcf0_cout` (devise) |
| Assets | AssetID → `crcf0_identifiantdelactif` ; Label → `crcf0_libelledelactif` ; Category → `crcf0_categorie` ; Location → `crcf0_emplacement` ; Condition → `crcf0_etat` (choix) ; AssignedUserID → `crcf0_identifiantdelutilisateurassigne` |
| Users | UserID → `crcf0_employeeid1` ; DisplayName → `crcf0_employeename` ; Email → `crcf0_employeeemail` ; Role → `crcf0_employeerole` |
| Journal | TicketID → `crcf0_ticketid` (texte) ; EventType → `crcf0_eventtype` ; Message → `crcf0_message` |

**Numérotation automatique :** colonnes à numérotation automatique Dataverse, formats `TCK-{SEQNUM:3}` (TicketID) et `INT-{SEQNUM:3}` (InterventionID). Le numéro est attribué par le serveur.

**Relations (D12) :** les tables sont reliées par **identifiants fonctionnels en texte** (`TCK-`, `AST-`, `EMP-`), pas par des colonnes de recherche Dataverse.

## 2. Rôles de sécurité

Trois rôles de sécurité Dataverse, visibles dans le centre d'administration Power Platform ([capture](captures/securite-roles-power-platform.png)) :

| Rôle | Périmètre |
|---|---|
| **AssetCare Employé** | lecture de **ses propres** tickets (niveau utilisateur) ; création de tickets |
| **AssetCare Technicien** | accès aux tickets et interventions nécessaires à son travail qui lui sont affectés |
| **AssetCare Responsable IT** | **organisation entière** sur les tables AssetCare |

**Aucun rôle n'a le privilège de suppression** : un ticket ou une intervention ne peut pas être supprimé, même par appel direct à l'API.

## 3. Règles métier

Deux **règles métier Dataverse** de portée « Table » (donc appliquées **côté serveur**, quel que soit le client : application canevas, application de gestion ou API) :

| Règle | Table | Effet |
|---|---|---|
| *Motif de refus obligatoire* | Tickets | si le statut est `Refusé`, le motif (`crcf0_raisondurefus`) est obligatoire : « Le motif du refus est obligatoire. » — un refus sans motif est bloqué |
| *Compte rendu et coût obligatoires* | Interventions | pour terminer une intervention (`crcf0_finintervention` renseigné), le compte rendu et le coût sont obligatoires : « Le compte rendu est obligatoire. », « Le coût est obligatoire pour terminer l'intervention » |

**Couverture des règles RG01 à RG12** du [cahier des charges](01-cahier-des-charges.md#6-règles-métier) :

| Règle | Mise en œuvre | Où |
|---|---|---|
| RG01 — équipement unique, existant avant le ticket | identifiant `AST-` ; le ticket est créé en choisissant un équipement de la liste | application (pas de contrainte serveur, D12) |
| RG02 — identifiant de ticket généré ; description et priorité obligatoires | numérotation automatique `TCK-` | serveur (numéro) ; application (champs obligatoires) |
| RG03 — l'auteur ne voit que ses tickets | rôle *AssetCare Employé* en lecture niveau utilisateur ; filtre `RequesterID` dans l'application | serveur + application |
| RG04 — modification seulement en Brouillon | boutons actifs seulement sur un brouillon ; aucun rôle ne peut supprimer | application ; serveur pour la suppression |
| RG05 — soumission → En attente d'approbation | bouton *Soumettre*, puis flux `AssetCareApprobation` | application + flux |
| RG06 — seul le responsable décide ; refus avec motif | approbation dans le flux 1 ; règle métier *Motif de refus obligatoire* | flux + serveur |
| RG07 — affectation seulement si Approuvé | écran *À valider*, liste « à affecter » limitée aux tickets approuvés ; plafond de 3 tickets actifs (D15) | application |
| RG08 — le technicien fait progresser son ticket et saisit un compte rendu | écran *Mes interventions* ; règle *Compte rendu et coût obligatoires* | application + serveur |
| RG09 — seul le responsable clôture | écran *À valider*, liste « à clôturer » ; vue *À clôturer* | application |
| RG10 — Refusé et Clôturé terminaux | aucune action proposée sur ces statuts | application |
| RG11 — transitions datées et traçables | colonnes de date par étape, approbateur, motif ; Journal pour les événements des flux | serveur (stockage) + flux |
| RG12 — relance des urgents > 24 h, sans doublon, journalisée | flux `AssetCareRelance`, anti-doublon par le Journal | flux |

## 4. Applications

### 4.1 Application canevas *AssetCare*

Tablette 1366 × 768, **responsive** (mise à l'échelle désactivée), six écrans. Code source de référence : [`powerapps/ecrans/`](../powerapps/ecrans/) ; version exacte : `.msapp` dans la solution.

| Écran | Rôles | Contenu |
|---|---|---|
| `ScrAccueil` | tous | 3 indicateurs, actions rapides, mode démonstration |
| `ScrEquipements` | employé, responsable | recherche, liste du parc, bouton *Signaler* |
| `ScrNouveauTicket` | employé | choix de l'équipement, priorité, description, brouillon ou soumission |
| `ScrMesTickets` | employé, responsable | filtres par statut, détail, historique, motif de refus, soumission d'un brouillon |
| `ScrAValider` | responsable | en attente (consultation), à affecter, à clôturer, techniciens et charge |
| `ScrMesInterventions` | technicien | démarrer, compte rendu, coût, marquer comme résolu |

**Choix techniques :**
- **Une seule variable d'identité**, `gMoi`, initialisée dans `App.OnStart` (D13). Le menu et les listes en dépendent.
- **Mode démonstration** (`gModeDemo`) : trois boutons sur l'accueil pour passer d'un rôle à l'autre. À mettre à `false` hors soutenance.
- **Enregistrements protégés par `IfError`** : un échec (par exemple une règle métier serveur) affiche la vraie erreur au lieu d'un faux succès.
- **Rafraîchissement** : `Refresh(Tickets)` à l'ouverture des écrans, car les flux modifient les données hors de l'application.

**Règle d'affectation (D15) :** techniciens triés du moins au plus chargé ; badge *Recommandé* ; plafond de **3 tickets actifs** (Affecté ou En cours) par technicien ; bouton *Au moins chargé* ; tickets à affecter triés par priorité.

Captures : [`powerapps/captures/app-canevas/`](../powerapps/captures/app-canevas/).

### 4.2 Application pilotée par modèle *AssetCare Gestion*

Application de back-office du responsable IT (nom unique `new_AssetCareGestion`), construite sur les mêmes tables.

- **Vues** sur les tickets : *À valider*, *À clôturer*, *En cours d'intervention*, *Urgents en retard*.
- **Formulaire Ticket à 3 onglets** : *Demande*, *Décision et affectation*, *Résolution* ([captures](../powerapps/captures/app-gestion/)).
- **Journal** : consultation des lignes écrites par les flux (notifications, relances, erreurs).
- **Interventions** : liste et génération de la fiche d'intervention Word (§6).

## 5. Flux Power Automate

Les trois flux sont dans la solution `AssetCare`. Détail des actions : [`powerautomate/README.md`](../powerautomate/README.md).

| Flux | Déclencheur | Conditions, boucles, variables | Gestion d'erreurs |
|---|---|---|---|
| `AssetCareApprobation` | Power Apps (V2), à la soumission ; répond tout de suite à l'application (D14) | condition `StatutValide` (revalidation du statut) ; boucle sur les responsables → `varApprobateurs` ; approbation « premier à répondre » ; condition `Approuve` / `MotifVide` ; `varErreur` | portées **Try/Catch** (*run after* échec, expiration, ignoré) : ligne `Erreur` dans le Journal et e-mail d'alerte |
| `AssetCareNotification` | Power Apps (V2), entrées `TicketID` et `Evenement` (Affecté, Résolu, Clôturé) | **Basculer** sur l'événement → `varFiltre` ; boucle d'envoi sur les destinataires ; ligne `Notification` dans le Journal | ligne `Erreur` exécutée seulement si la boucle échoue |
| `AssetCareRelance` | planifié, chaque jour à 08:00 (UTC+01:00) | filtre : en attente, priorité Haute, soumis il y a plus de 24 h ; boucle ; condition **anti-doublon** (aucune ligne `Relance` dans le Journal depuis 24 h) ; compteur `varNbRelances` ; récapitulatif si > 0 | e-mail d'alerte si la portée `Principal` échoue ou expire |

**Refus (D19) :** l'e-mail au demandeur est envoyé **directement par `AssetCareApprobation`**, sans appel du flux enfant `AssetCareNotification` : les flux enfants ne fonctionnent pas avec les connexions « utilisateurs en exécution seule » (`ChildFlowUnsupportedForInvokerConnections`).

**Anti-doublon par le Journal :** avant chaque relance, le flux 3 lit le Journal (`crcf0_journals`, même `TicketID`, `EventType = Relance`, depuis 24 h). Une deuxième exécution le même jour n'envoie donc rien.

## 6. Modèle Word — fiche d'intervention

Modèle Word [`powerapps/modeles-word/fiche-intervention.docx`](../powerapps/modeles-word/fiche-intervention.docx), chargé dans Dynamics 365 sur la table Interventions. Depuis la liste des interventions d'*AssetCare Gestion*, le menu *Modèles Word* génère la fiche d'une intervention (exemple : INT-001).

Preuves : [`interventions-liste-modeles-word.png`](../powerapps/captures/app-gestion/interventions-liste-modeles-word.png), [`fiche-intervention-generee.png`](../powerapps/captures/app-gestion/fiche-intervention-generee.png).

## 7. API OData

Les tables sont exposées par l'**API Web Dataverse (OData v4)**, avec l'authentification Microsoft Entra ID et les rôles de sécurité du compte appelant.

- Racine : `https://org66834f3d.crm4.dynamics.com/api/data/v9.2/`
- Tous les tickets : `https://org66834f3d.crm4.dynamics.com/api/data/v9.2/crcf0_tickets`
- Cinq tickets, deux colonnes : `https://org66834f3d.crm4.dynamics.com/api/data/v9.2/crcf0_tickets?$select=crcf0_identifiantduticket,crcf0_statut&$top=5`

Testé : la requête renvoie 5 tickets avec les deux colonnes demandées (T10).

## 8. Power BI

Rapport [`powerbi/AssetCare.pbix`](../powerbi/AssetCare.pbix) construit dans **Power BI Desktop**, connecté à **Dataverse par l'API OData** (connecteur *Flux OData*, URL du §7), en mode import. Le **service Power BI en ligne n'est pas activé** pour le tenant universitaire : le rapport n'est pas publié et s'actualise depuis Desktop. Détail : [docs/10](10-powerbi-tableau-de-bord.md).

## 9. Cycle de vie réalisé

```
Brouillon → En attente d'approbation → Approuvé → Affecté → En cours → Résolu → Clôturé
                                     ↘ Refusé (motif obligatoire)
```

| Transition | Qui | Où | Notification |
|---|---|---|---|
| → En attente | employé | application, lance le flux 1 | demande d'approbation aux responsables |
| → Approuvé / Refusé | responsable | Outlook, Teams ou centre Approbations | Refusé : employé, e-mail envoyé par le flux 1 (D19) |
| → Affecté | responsable | À valider | technicien |
| → En cours | technicien | Mes interventions | aucune |
| → Résolu | technicien | Mes interventions | responsables et employé (D16) |
| → Clôturé | responsable | À valider | employé |

### Écarts avec la conception V0.4

| Prévu | Réalisé | Raison |
|---|---|---|
| Données et objets dans Dynamics NAV 2018 | Données, règles et rôles dans Dataverse (Dynamics 365) | D11, D18 |
| Identité = utilisateur de la connexion NAV (D2) | Identité = utilisateur Microsoft 365 ; rôles Dataverse ; mode démonstration dans l'application | D18 |
| Collections dans `OnStart` | Lecture directe des tables | Les collections n'étaient pas à jour dans Studio |
| Formules nommées (`App.Formulas`) | Variable `gMoi` et formules en ligne | D13 |
| Résolu → responsables | Résolu → responsables **et** employé | D16 |
| Refus notifié par le flux 2 en flux enfant | E-mail de refus envoyé par le flux 1 | D19 |

## 10. Limites et perspectives

**Limites**
- **Licence Power Apps par utilisateur** : chaque compte doit avoir une licence.
- **Liens en texte** (D12) : sans colonnes de recherche, Dataverse ne contrôle pas qu'un `AssetID` ou un `RequesterID` existe ; les dates de cycle de vie sont aussi stockées en colonnes texte.
- **Transitions de statut** : les rôles limitent la lecture et la suppression, et les règles métier bloquent les refus sans motif et les interventions incomplètes ; mais l'ordre des statuts (qui peut passer à quel statut) est contrôlé par l'application et les flux.
- **Mode démonstration** : il permet de prendre n'importe quel rôle dans l'application ; désactiver (`gModeDemo = false`) hors démonstration.
- **Flux planifié** : licence Power Automate Premium requise (D17).
- **Avertissements de délégation** (triangles jaunes) : sans effet sous 500 lignes, à revoir avec un vrai volume.
- **Power BI** : pas de publication en ligne (service non activé pour le tenant).

**Perspectives**
- Application **mobile** (application canevas au format téléphone).
- **Pièces jointes** sur le ticket (photo de la panne).
- **SLA** : délais cibles par priorité, alertes et indicateurs de respect.
