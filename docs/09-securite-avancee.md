# AssetCare — Bonus sécurité avancée (V1.0)

> **Statut : réalisé et testé dans Dataverse.** Les contrôles s'appuient sur les **rôles de sécurité** et les **règles métier** de Dynamics 365 / Dataverse, testés avec deux comptes (T09). La conception V0.3, prévue pour Dynamics NAV, est remplacée (D18).

## Objectif

Empêcher l'accès aux tickets et interventions d'autrui, y compris si l'utilisateur contourne les filtres de l'interface Power Apps (appel direct à l'API OData, application de gestion). Principe : **refuser par défaut**, et vérifier identité + rôle + propriété + état du dossier.

## Acteurs et périmètres

- **EMPLOYE** : voit les équipements qui lui sont affectés et les tickets dont il est demandeur. Crée ses tickets, gère ses *brouillons*, les soumet et consulte les réponses.
- **TECHNICIEN** : voit les tickets **affectés à lui-même** et les interventions associées. Modifie uniquement le compte rendu, le coût et les transitions autorisées (`Affecté → En cours → Résolu`).
- **RESPONSABLE_IT** : voit tous les équipements, tickets, interventions et le Journal ; approuve ou refuse, affecte, et clôture les tickets résolus.

## Matrice d'autorisations (V1)

| Action | Employé | Technicien | Responsable IT |
|---|---|---|---|
| Lire équipement | Seulement affecté à lui | Seulement associé à ses tickets affectés | Tous |
| Lire ticket | Seulement créé par lui | Seulement affecté à lui | Tous |
| Créer ticket | Oui, pour son équipement | Non | Non (MVP, D9) |
| Modifier ticket | Son propre brouillon uniquement | Non | Modifications encadrées par statut |
| Supprimer ticket | **Non** | **Non** | **Non** |
| Soumettre ticket | Son propre brouillon | Non | Non |
| Approuver/refuser | Non | Non | Oui, si en attente |
| Affecter un technicien | Non | Non | Oui, si approuvé |
| Lire intervention | Sur son ticket : lecture du suivi autorisé | Seulement les siennes | Toutes |
| Démarrer / résoudre intervention | Non | Seulement la sienne | Non |
| Clôturer ticket | Non | Non | Oui, si résolu |
| Voir rapport global (Power BI) | Non | Non | Oui |

## Règles de sécurité

- **SEC-01 Authentification** : chaque requête est liée à l'utilisateur Microsoft 365 authentifié (Microsoft Entra ID) ; un `UserID` envoyé par l'app n'est jamais une preuve.
- **SEC-02 Autorisation** : pour chaque lecture ou mutation, le rôle de sécurité Dataverse s'applique, ainsi que la relation au dossier (`RequesterID`, `AssignedTechnicianID`, `AssignedUserID`) dans l'application.
- **SEC-03 Sécurité côté données** : les écrans masqués, la formule `Filter()` et les variables Power Apps améliorent l'UX, mais **ne constituent pas une barrière d'autorisation** ; la barrière est le rôle de sécurité Dataverse.
- **SEC-04 Moindre privilège** : aucun rôle ne peut supprimer ; l'employé ne lit que ses propres tickets ; seul le responsable IT a la portée « organisation ».
- **SEC-05 Machine d'états** : refus sans motif et intervention terminée sans compte rendu ni coût bloqués par des **règles métier côté serveur** ; l'ordre des autres transitions est contrôlé par l'application et les flux (limite, voir [docs/13 §10](13-realisation-power-platform.md#10-limites-et-perspectives)).
- **SEC-06 Journal d'audit** : les flux écrivent dans le Journal les notifications, relances et erreurs ; les dates et l'approbateur sont enregistrés sur le ticket.
- **SEC-07 Flux** : le flux d'approbation revalide le statut avant d'écrire, et identifie l'approbateur par son adresse convertie en `UserID`.
- **SEC-08 Erreurs** : une écriture refusée par Dataverse est affichée par `IfError` sans faux succès ; une erreur de flux est journalisée.
- **SEC-09 Démonstration** : comptes de test fictifs, sans mot de passe dans GitHub ; secrets et clés exclus du dépôt.

## Mise en œuvre réalisée

1. **Identité** : l'utilisateur Microsoft 365 connecté. L'application retrouve son rôle métier dans la table Users (`gMoi`), pour l'affichage seulement.
2. **Rôles de sécurité Dataverse** ([capture](captures/securite-roles-power-platform.png)) :
   - *AssetCare Employé* : lecture de **ses propres** tickets ;
   - *AssetCare Technicien* : tickets et interventions qui lui sont affectés ;
   - *AssetCare Responsable IT* : **organisation entière** ;
   - aucun privilège de suppression.
3. **Règles métier** (portée Table, donc serveur) : *Motif de refus obligatoire*, *Compte rendu et coût obligatoires*.
4. **Power Apps** : masque les actions inutiles au rôle (confort). Le mode démonstration (`gModeDemo`) permet de changer de rôle dans l'interface **sans changer les droits Dataverse** du compte connecté ; il est à désactiver hors démonstration.

## Recette sécurité

Ces tests utilisent **deux comptes licenciés**. Statut global : **Réussi** (voir [plan de tests](../tests/plan-de-tests.md), T09).

| Test | Identité | Action | Attendu | Statut |
|---|---|---|---|---|
| SEC-T01 | EMP-001 | Consulter son ticket | Autorisé | Réussi |
| SEC-T02 | EMP-002 | Consulter un ticket créé par EMP-001 | Refusé, y compris par l'API OData | Réussi (T09) |
| SEC-T03 | TECH-001 | Modifier un ticket non affecté à lui | Refusé | Réussi |
| SEC-T04 | EMP-001 | Passer un ticket à `Approuvé` | Refusé | Réussi |
| SEC-T05 | MAN-001 | Approuver un ticket en attente | Autorisé et tracé (date, approbateur) | Réussi (constaté, voir T05) |
| SEC-T06 | EMP-001 | Supprimer son ticket soumis | Refusé (aucun privilège de suppression) | Réussi (T07) |
| SEC-T07 | TECH-001 | Accéder au rapport global | Refusé | Réussi |
| SEC-T08 | MAN-001 | Consulter le rapport global | Autorisé | Réussi |
| SEC-T09 | Responsable IT | Refuser sans motif (formulaire ou API) | Refusé par la règle métier | Réussi (T04) |
| SEC-T10 | EMP-002 | Lire le ticket d'EMP-001 avec un `$filter` OData | Aucune ligne renvoyée | Réussi |

**Preuves à garder** : captures de chaque compte, réponses refusées, Journal, historique des exécutions de flux.
