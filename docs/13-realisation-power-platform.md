# AssetCare — Réalisation Power Platform (V0.5)

> **Statut :** application Power Apps et trois flux Power Automate **réalisés et testés manuellement** par l'étudiante, sur **Dataverse** (environnement `ERP`). NAV n'est pas encore branché : voir [docs/12 §9](12-decisions-conception.md#9-décisions-de-réalisation-v05) (D11).

## 1. Données (Dataverse)

Cinq tables, créées par import du classeur `powerapps/assetcare_donnees_demo.xlsx`, plus la table `Journal`. Préfixe d'éditeur : `crcf0_`.

| Table (nom affiché) | Nom logique | Rôle |
|---|---|---|
| Users | `crcf0_users` (ensemble : `crcf0_userses`) | Utilisateurs de démonstration et rôle |
| Assets | `crcf0_equipement` | Parc d'équipements |
| Tickets | `crcf0_ticket` (ensemble : `crcf0_tickets`) | Demandes et cycle de vie |
| Interventions | `crcf0_intervention` | Compte rendu et coût |
| Journal | à relever | Notifications, relances et erreurs (D7) |

**Noms logiques de colonnes relevés** (utiles dans les filtres OData des flux) :

| Table | Colonne affichée | Nom logique |
|---|---|---|
| Tickets | TicketID | `crcf0_identifiantduticket` |
| Tickets | Status | `crcf0_statut` |
| Tickets | ApproverID | `crcf0_identifiantdelapprobateur` |
| Tickets | ApprovedAt | `crcf0_datedapprobation` |
| Tickets | identifiant technique (GUID) | `crcf0_ticketid` |
| Users | UserID | `crcf0_employeeid1` |
| Users | Email | `crcf0_employeeemail` |
| _à compléter_ | Priority, SubmittedAt, Role, Journal.TicketID, Journal.EventType | à relever dans *Tables → Colonnes → Options avancées* |

**Relations :** les tables sont reliées par **identifiants fonctionnels en texte** (`TCK-`, `AST-`, `EMP-`), pas par des colonnes de recherche Dataverse (D12).

## 2. Application Power Apps

Application canevas tablette 1366 × 768, **responsive** (mise à l'échelle désactivée), six écrans. Code source de référence : [`powerapps/ecrans/`](../powerapps/ecrans/) ; version exacte : `.msapp` et solution exportée.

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
- **Enregistrements protégés par `IfError`** : un échec affiche la vraie erreur au lieu d'un faux succès.
- **Numérotation** : plus grand numéro existant + 1 (`TCK-`, `INT-`), au lieu de `CountRows`, qui renvoie un nombre mis en cache par Dataverse.
- **Rafraîchissement** : `Refresh(Tickets)` à l'ouverture des écrans, car les flux modifient les données hors de l'application.

**Règle d'affectation (D15) :** techniciens triés du moins au plus chargé ; badge *Recommandé* ; plafond de **3 tickets actifs** (Affecté ou En cours) par technicien ; bouton *Au moins chargé* ; tickets à affecter triés par priorité.

## 3. Flux Power Automate

Les trois flux sont dans la solution `AssetCare`. Détail des actions : [`powerautomate/README.md`](../powerautomate/README.md).

| Flux | Déclencheur | Exigences démontrées |
|---|---|---|
| `AssetCareApprobation` | Power Apps (V2), à la soumission | revalidation du statut, boucle et variable (approbateurs), approbation, conditions, Try/Catch avec *run after*, appel du flux enfant |
| `AssetCareNotification` | Power Apps (V2) ou flux 1 | `Switch` sur l'événement, boucle sur les destinataires, e-mail HTML, journalisation, *run after* sur échec |
| `AssetCareRelance` | planifié, 08:00 (Afrique centrale et occidentale) | filtre sur les tickets urgents de plus de 24 h, anti-doublon par le Journal, compteur, résumé, alerte sur échec |

## 4. Cycle de vie réalisé

```
Brouillon → En attente d'approbation → Approuvé → Affecté → En cours → Résolu → Clôturé
                                     ↘ Refusé (motif obligatoire)
```

| Transition | Qui | Où | Notification |
|---|---|---|---|
| → En attente | employé | application, lance le flux 1 | demande d'approbation aux responsables |
| → Approuvé / Refusé | responsable | Outlook, Teams ou centre Approbations | Refusé : employé |
| → Affecté | responsable | À valider | technicien |
| → En cours | technicien | Mes interventions | aucune |
| → Résolu | technicien | Mes interventions | responsables et employé (D16) |
| → Clôturé | responsable | À valider | employé |

## 5. Écarts avec la conception V0.4

| Prévu | Réalisé | Raison |
|---|---|---|
| Données dans NAV, contrôles dans les triggers NAV (D1) | Données dans Dataverse, contrôles dans l'application et les flux | NAV pas encore joignable depuis le cloud (H1 non prouvée) — D11 |
| Identité = `USERID()` NAV (D2) | Identité = adresse Microsoft 365, mode démonstration | Sans NAV ; limite de sécurité documentée |
| Collections dans `OnStart` | Lecture directe des tables | Les collections n'étaient pas à jour dans Studio |
| Formules nommées (`App.Formulas`) | Variable `gMoi` et formules en ligne | Les formules nommées ne se recalculaient pas au changement de rôle — D13 |
| Résolu → responsables | Résolu → responsables **et** employé | L'employé sait que son équipement est utilisable avant la clôture — D16 |

## 6. Limites connues

- **La sécurité est côté client** : un utilisateur qui accède directement à Dataverse n'est pas soumis aux règles de l'application. La vraie barrière reste à faire dans NAV (bonus sécurité, docs/09).
- **Le mode démonstration** permet de prendre n'importe quel rôle : désactiver (`gModeDemo = false`) hors démonstration.
- **Numérotation** : deux créations à la même seconde peuvent encore obtenir le même numéro. Les souches NAV régleront ce point.
- **Avertissements de délégation** (triangles jaunes) : sans effet sous 500 lignes, à revoir avec un vrai volume.
