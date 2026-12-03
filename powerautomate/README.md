# Power Automate — les trois flux (V1.0)

Flux créés dans la solution **AssetCare** (environnement `ERP`), sur Dataverse. Export : solution complète dans [`../solution/`](../solution/). Les filtres utilisent les **noms logiques** listés dans [docs/13 §1](../docs/13-realisation-power-platform.md#1-données-dataverse).

## Fichiers

| Dossier / fichier | Contenu |
|---|---|
| `flux/AssetCareApprobation.json` | définition exportée du flux 1 |
| `flux/AssetCareNotification.json` | définition exportée du flux 2 |
| `flux/AssetCareRelance.json` | définition exportée du flux 3 |
| `email/modele-email-assetcare.html` | modèle HTML des e-mails envoyés |
| `email/apercus/` | e-mails reçus : employé, technicien, responsable IT (flux 1 et flux 3) |
| `captures/` | concepteur des flux (voir [Preuves](#preuves)) |

Ces JSON servent à la lecture ; pour installer les flux, importer la solution.

Règles apprises pendant la construction :
- toute expression (`utcNow()`, `first(...)`, `true`, `0`) doit être une **pastille fx**, jamais du texte ;
- les valeurs venant de l'approbation (commentaires, répondant) se lisent par **expression**, sinon le concepteur ajoute des boucles inutiles ;
- **aucun espace** autour d'une pastille dans un filtre (`eq '[RequesterID]'`) ;
- une apostrophe dans un filtre s'écrit `''` (`'En attente d''approbation'`) ;
- le résultat d'une approbation en français vaut `Approuver` (et non `Approve`) : la condition teste les deux.

## Flux 2 — `AssetCareNotification`

- **Déclencheur :** Power Apps (V2), entrées `TicketID` et `Evenement` (Affecté, Résolu, Clôturé ; le refus est notifié par le flux 1, D19).
- `varFiltre` (chaîne) ; `LireTicket` (Tickets, 1 ligne).
- **Basculer** sur `Evenement` : chaque cas définit `varFiltre`.
  - Refusé, Clôturé : `crcf0_employeeid1 eq '<RequesterID>'`
  - Affecté : `crcf0_employeeid1 eq '<AssignedTechnicianID>'`
  - Résolu : rôle `RESPONSABLE_IT` **ou** `crcf0_employeeid1 eq '<RequesterID>'`
- `LireDestinataires` (Users, filtre `varFiltre`) puis **boucle** : e-mail HTML ([modèle](email/modele-email-assetcare.html)) et ligne `Notification` dans le Journal.
- Après la boucle : ligne `Erreur` dans le Journal, exécutée **seulement si la boucle échoue**.
- **Répondre à une application ou un flux PowerApp** (après réussite, échec ou action ignorée).

## Flux 1 — `AssetCareApprobation`

- **Déclencheur :** Power Apps (V2), entrée `TicketID`.
- Variables `varErreur`, `varApprobateurs`.
- **Réponse immédiate à Power Apps**, avant le traitement : l'application n'attend pas la décision (sinon erreur 502 après environ 2 minutes).
- **Portée `TRY`**
  - `LireTicket`, puis boucle `PourLeTicket` (1 ligne).
  - Condition `StatutValide` : statut = `En attente d'approbation`, sinon `varErreur`.
  - `LireResponsables` et boucle : construction de `varApprobateurs`.
  - `Approbation` : *Approuver/Refuser – Le premier à répondre*.
  - `LireApprobateur` : adresse du répondant convertie en `UserID`.
  - Condition `Approuve` (`Approve` **ou** `Approuver`) :
    - oui : mise à jour du ticket (`Approuvé`, date, approbateur). L'ID de ligne est `items('PourLeTicket')?['crcf0_ticketid']`, et non le numéro TCK.
    - non : condition `MotifVide` ; sans motif, `varErreur` et le ticket reste en attente (T04) ; avec motif, `Refusé` + motif, puis **e-mail de refus envoyé directement** au demandeur. Pas de flux enfant (D19) : les flux enfants sont incompatibles avec les connexions « utilisateurs en exécution seule » (`ChildFlowUnsupportedForInvokerConnections`).
  - Si `varErreur` n'est pas vide : ligne `Erreur` dans le Journal, puis **Terminer** (Échec).
- **Portée `Catch`**, exécutée si TRY échoue, expire ou est ignorée : ligne `Erreur` avec `string(result('TRY'))`, et e-mail d'alerte.

## Flux 3 — `AssetCareRelance`

- **Déclencheur :** périodicité quotidienne, 08:00, fuseau (UTC+01:00) Afrique centrale et occidentale.
- Variables `varNbRelances` (entier), `varResponsables` (chaîne).
- **Portée `Principal`**
  - adresses des responsables dans `varResponsables` ;
  - `LireUrgents` : en attente, priorité Haute, soumis il y a plus de 24 h (`addHours(utcNow(), -24)`) ;
  - boucle : `LireRelances` dans le Journal (même ticket, `Relance`, depuis 24 h) ; condition **anti-doublon** `length(...) = 0` : e-mail, ligne `Relance`, incrément du compteur ;
  - si `varNbRelances > 0` : e-mail récapitulatif.
- E-mail d'alerte à l'administrateur, exécuté **seulement si `Principal` échoue ou expire**.
- **Licence :** un flux planifié utilisant Dataverse exige une licence Power Automate Premium. Licence en place : le flux s'exécute chaque jour (D17).

## Appels depuis Power Apps

| Bouton | Appel |
|---|---|
| `nt_Soumettre`, `mt_Soumettre` | `AssetCareApprobation.Run(<TicketID>)` |
| `avt_Btn`, `avT_Auto` | `AssetCareNotification.Run(t; "Affecté")` |
| `mi_Resolu` | `AssetCareNotification.Run(t; "Résolu")` |
| `av2_Btn` | `AssetCareNotification.Run(t; "Clôturé")` |

`t` est lu avec `With({t: ...})` **avant** la mise à jour, car le ticket change de liste après.

## Preuves

| Capture | Contenu |
|---|---|
| `captures/flux1-approbation-try-catch.png` | flux 1 : variables, portée `TRY` (`LireTicket`, `StatutValide`, `Condition`), portée `CATCH` |
| `captures/flux2-notification-1-commutateur.png` | flux 2 : déclencheur, `LireTicket`, commutateur sur l'événement |
| `captures/flux2-notification-2-envoi-et-journal.png` | flux 2 : boucle d'envoi, ligne Journal, branche d'erreur |
| `email/apercus/*.png` | e-mails reçus par chaque acteur |

<p>
  <img src="captures/flux1-approbation-try-catch.png" width="49%" alt="Flux 1 Approbation">
  <img src="email/apercus/employe.png" width="49%" alt="E-mail reçu par l'employé">
</p>

Exécutions (approuvée, refusée, refus sans motif, deux exécutions successives du flux 3) vérifiées : voir le [plan de tests](../tests/plan-de-tests.md).
