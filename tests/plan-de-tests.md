# AssetCare — Plan de tests V1.0

## État

- **Environnement :** Dynamics 365 en cloud / Dataverse, environnement `ERP` (bac à sable), application canevas, application *AssetCare Gestion* et trois flux.
- **Hors ligne :** validation des CSV via `scripts/verifier_donnees.py` ; elle ne teste ni Dataverse ni les rôles de sécurité.
- **Statuts :** **Réussi** = observé par l'étudiante dans l'environnement `ERP`.
- **Preuves :** une capture par test, nommée comme indiqué dans `docs/captures/`.

## Tests de recette T01 à T10

| ID | Ancien ID | Scénario | Résultat attendu | Résultat obtenu | Statut | Preuve |
|---|---|---|---|---|---|---|
| T01 | MET-01 | L'employé crée puis modifie un brouillon | Opération acceptée, auteur enregistré | Brouillon créé, modifié puis soumis depuis *Mes tickets* ; auteur enregistré | Réussi | `docs/captures/t01-brouillon.png` |
| T02 | MET-02 | L'employé soumet un ticket complet | Statut « En attente d'approbation », demande d'approbation envoyée aux responsables | Statut « En attente », demande d'approbation reçue par e-mail | Réussi | `docs/captures/t02-soumission.png` ; aperçu [`responsable-it-flux1-approbation.png`](../powerautomate/email/apercus/responsable-it-flux1-approbation.png) |
| T03 | — | Le technicien tente d'approuver un ticket | Refusé : seuls les responsables IT reçoivent la demande d'approbation (flux 1) ; aucune action d'approbation dans ses écrans | Approbation impossible pour le technicien | Réussi | `docs/captures/t03-technicien-approbation.png` |
| T04 | MET-06 | Le responsable refuse sans motif | Action bloquée (règle métier *Motif de refus obligatoire*, condition `MotifVide` du flux 1) ; ticket toujours en attente ; ligne `Erreur` dans le Journal | Refus bloqué, ticket en attente, ligne `Erreur` écrite | Réussi | `docs/captures/t04-refus-sans-motif.png` |
| T05 | MET-03 | Le responsable approuve et affecte | Statut « Approuvé » (date, approbateur) puis « Affecté » ; technicien notifié | Approbation : statut « Approuvé », date et approbateur écrits par le flux 1. Affectation : statut « Affecté », technicien notifié | Réussi | `docs/captures/t05-approbation-affectation.png` ; aperçu [`technicien.png`](../powerautomate/email/apercus/technicien.png) |
| T06 | MET-04, MET-05 | Le technicien résout ; le responsable clôture | Dates, acteurs, compte rendu et coût conservés ; demandeur notifié | Dates, compte rendu et coût conservés ; ticket clôturé ; demandeur notifié | Réussi | `docs/captures/t06-resolution-cloture.png` ; formulaire [`ticket-formulaire-3-resolution.png`](../powerapps/captures/app-gestion/ticket-formulaire-3-resolution.png) |
| T07 | — | L'employé tente de supprimer un ticket soumis | Suppression refusée (aucun rôle n'a le privilège de suppression) | Suppression refusée | Réussi | `docs/captures/t07-suppression-refusee.png` |
| T08 | MET-07 | Relance planifiée sur un ticket haute priorité en retard | 1ʳᵉ exécution : une relance envoyée et journalisée ; 2ᵉ exécution : aucun doublon | Relance envoyée et journalisée ; aucun doublon à la 2ᵉ exécution | Réussi | `docs/captures/t08-relance-anti-doublon.png` |
| T09 | SEC-T02 | Un second compte (autre employé) tente de lire le ticket du premier | Aucune ligne visible (rôle *AssetCare Employé*, lecture de ses propres tickets) | Aucune ligne visible pour le second compte | Réussi | `docs/captures/t09-second-compte.png` |
| T10 | — | Lecture des tickets par l'API OData : `/api/data/v9.2/crcf0_tickets?$select=crcf0_identifiantduticket,crcf0_statut&$top=5` | Réponse JSON avec 5 tickets et les deux colonnes demandées | 5 tickets renvoyés avec `crcf0_identifiantduticket` et `crcf0_statut` | Réussi | `docs/captures/t10-api-odata.png` |

### Autres vérifications constatées

| Scénario | Résultat obtenu | Statut |
|---|---|---|
| Refus avec motif : statut « Refusé », motif visible, e-mail au demandeur | constaté | Réussi — aperçu [`employe.png`](../powerautomate/email/apercus/employe.png) |
| Changement de rôle (mode démonstration) : menu et listes adaptés | constaté | Réussi |
| Erreur volontaire (TicketID inexistant) : ligne Erreur dans le Journal | constaté | Réussi |
| Plafond de 3 tickets actifs : bouton « Complet » | constaté | Réussi |

## Tests de sécurité

Les tests `SEC-T*` sont décrits dans [docs/09](../docs/09-securite-avancee.md). Ils s'appuient sur les rôles de sécurité Dataverse et ont été exécutés avec deux comptes licenciés (T09 **Réussi**).

## Tests du bonus Power BI

- BI-01 : chaque relation a des clés existantes, sans doublon côté dimension.
- BI-02 : `Tickets terminés` exclut les tickets refusés.
- BI-03 : les durées de résolution ne sont jamais négatives.
- BI-04 : la somme des coûts des interventions terminées correspond à la source.
- BI-05 : filtres prioritaires et périodes fonctionnent sans chemin relationnel ambigu.
- BI-06 : le rapport n'est pas diffusé hors responsable IT (service en ligne non activé).

Résultats BI-01 à BI-05 : réussis.

## Consignation

Pour chaque test, consigner : acteur, date, étapes, résultat obtenu, capture et statut. Ne jamais écrire de vrais identifiants ou mots de passe dans GitHub.
