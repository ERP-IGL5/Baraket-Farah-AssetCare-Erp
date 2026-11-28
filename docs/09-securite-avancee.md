# AssetCare — Bonus sécurité avancée (conception V0.3)

> **Statut : conçu, non implémenté.** Aucune connexion NAV/Power Apps n'est disponible. Les contrôles décrits devront être adaptés à la version NAV et testés sur la source/API réelle.

## Objectif

Empêcher l'accès aux équipements, tickets et interventions d'autrui, y compris si l'utilisateur contourne les filtres de l'interface Power Apps. Principe : **refuser par défaut**, et vérifier identité + rôle + propriété + état du dossier sur toute lecture ou écriture.

## Acteurs et périmètres

- **EMPLOYE** : voit les équipements qui lui sont affectés et les tickets dont il est demandeur. Crée, modifie et supprime seulement ses *brouillons*. Peut soumettre ses brouillons et consulter les réponses.
- **TECHNICIEN** : voit les tickets **approuvés et affectés à lui-même** et les interventions associées. Modifie uniquement le compte rendu et les transitions autorisées (`Affecté → En cours → Résolu`).
- **RESPONSABLE_IT** : voit tous les équipements, tickets, historiques et interventions, approuve ou refuse, assigne, et clôture les tickets résolus. Administre le catalogue des équipements.

## Matrice d'autorisations (V1)

| Action | Employé | Technicien | Responsable IT |
|---|---|---|---|
| Lire équipement | Seulement affecté à lui | Seulement associé à ses tickets affectés | Tous |
| Lire ticket | Seulement créé par lui | Seulement affecté à lui | Tous |
| Créer ticket | Oui, en brouillon, pour son équipement | Non | Oui selon processus métier |
| Modifier / supprimer ticket | Son propre brouillon uniquement | Non | Modifications encadrées par statut |
| Soumettre ticket | Son propre brouillon | Non | Selon processus métier |
| Approuver/refuser | Non | Non | Oui, si en attente |
| Affecter un technicien | Non | Non | Oui, si approuvé |
| Lire intervention | Sur son ticket : lecture du suivi autorisé | Seulement les siennes | Toutes |
| Démarrer / résoudre intervention | Non | Seulement la sienne | Non |
| Clôturer ticket | Non | Non | Oui, si résolu |
| Voir rapport global | Non | Non | Oui |

## Règles de sécurité proposées

- **SEC-01 Authentification** : chaque requête métier est liée à l'identité authentifiée de la connexion NAV (`USERID()`) ; un `UserID` envoyé par l'app n'est jamais une preuve. Avec le connecteur NAV, cette identité n'est fiable que si **chaque utilisateur a sa propre connexion** (Plan A, voir ci-dessous).
- **SEC-02 Autorisation** : pour chaque lecture ou mutation, vérifier le rôle effectif **et** la relation au dossier (`RequesterID`, `AssignedTechnicianID`, `AssignedUserID`).
- **SEC-03 Sécurité côté données** : les écrans masqués, la formule `Filter()` et les variables Power Apps améliorent l'UX, mais **ne constituent pas une barrière d'autorisation**. Les règles doivent être appliquées en NAV / dans un service intermédiaire sécurisé.
- **SEC-04 Moindre privilège** : ne jamais exposer une connexion technique ayant tous les droits aux utilisateurs finaux sans une couche serveur qui contrôle leur identité et autorise chaque opération.
- **SEC-05 Machine d'états** : interdire toute transition ou suppression hors règles métier, même par appel API direct.
- **SEC-06 Journal d'audit** : conserver auteur, action, ticket, ancien/nouveau statut, horodatage et issue des actions sensibles ; le journal ne doit pas être modifiable par les employés.
- **SEC-07 Flux** : Power Automate doit revalider identité, statut et approbateur autorisé avant d'écrire dans NAV ; ne pas considérer une adresse email, un ID transmis par Power Apps ou une réponse d'approbation isolée comme une preuve suffisante.
- **SEC-08 Erreurs** : réponse "accès refusé" sans fuite d'informations sur les dossiers d'autres personnes. Conserver une trace de l'échec pour la démonstration.
- **SEC-09 Démonstration** : comptes de test fictifs, sans mot de passe dans GitHub ; secrets, clés et URL internes exclus du dépôt.

## Mise en œuvre retenue (V0.3 — à prouver par le POC)

Décisions D1 à D3 de [12-decisions-conception.md](12-decisions-conception.md). Le connecteur Power Apps « Dynamics NAV » ne fait que du CRUD sur lignes de tables et s'authentifie par identifiant + mot de passe : **l'identité vue par NAV est celle de la connexion**.

1. **Identité (D2)** : une connexion NAV par utilisateur. NAV lit `USERID()`, retrouve rôle et `UserID` fonctionnel dans `AssetCare User Setup`. Le client n'envoie jamais son identité. *Plan B* : connexion de service unique + flux qui lit l'identité de l'appelant dans le contexte du déclencheur Power Apps ; plus faible, à documenter.
2. **Écritures (D1, SEC-05)** : les triggers `OnInsert` / `OnModify` / `OnDelete` des tables Ticket, Intervention et Asset appellent `AssetCare Workflow.CheckTransition` : rôle effectif, relation au dossier, statut courant, champs obligatoires (motif de refus, technicien). Même un `PATCH` OData direct passe par là.
3. **Lectures (D3)** : les pages publiées filtrent dans `OnOpenPage` avec `FilterGroup(2)` selon `USERID()`. À prouver : un `$filter` du client ne doit pas lever ce filtre. Repli : *Security Filter* dans le jeu de permissions, ou une page publiée par rôle.
4. **Compte de service `SVC-FLOW` (D4)** : jeu de permissions `ASSETCARE-FLOW` limité aux pages Ticket et Journal. Seul compte autorisé à passer `En attente` → `Approuvé` / `Refusé`, et seulement si l'acteur transmis correspond à un `RESPONSABLE_IT` actif dans `User Setup`. Les flux revalident le statut avant d'écrire (SEC-07).
5. **Power Apps** : masque les actions inutiles au rôle (confort). Le rôle affiché vient d'une lecture de `User Setup` ; il n'est **jamais** une preuve d'autorisation.
6. **Refus et audit (SEC-06, SEC-08)** : un accès refusé est journalisé (`EventType = AccesRefuse`) sans révéler l'existence du dossier d'autrui.

> **Attention :** un jeu de permissions NAV seul ne filtre pas les lignes ; le filtrage par utilisateur n'existe que s'il est implémenté (point 3) **et prouvé** sur l'instance du projet (SEC-T02, SEC-T10).

## Exemples de contrôles (pseudo-code métier, pas du code NAV compilable)

```text
consulterTicket(session, ticketId):
  ticket = repository.find(ticketId)
  if role(session) == RESPONSABLE_IT: return ticket
  if role(session) == EMPLOYE and ticket.RequesterID == session.UserID: return ticket
  if role(session) == TECHNICIEN and ticket.AssignedTechnicianID == session.UserID: return ticket
  deny()

resoudreTicket(session, ticketId, compteRendu):
  ticket = repository.find(ticketId)
  require(role(session) == TECHNICIEN)
  require(ticket.AssignedTechnicianID == session.UserID)
  require(ticket.Status == "En cours")
  require(nonVide(compteRendu))
  sauvegarderEtJournaliser()
```

## Recette sécurité (à exécuter après connexion NAV)

| Test | Identité | Action | Attendu |
|---|---|---|---|
| SEC-T01 | EMP-001 | Consulter son TCK-012 | Autorisé |
| SEC-T02 | EMP-002 | Consulter TCK-012 (créé par EMP-001) | Refusé, y compris accès direct API |
| SEC-T03 | TECH-001 | Modifier TCK-004 (non affecté à lui) | Refusé |
| SEC-T04 | EMP-001 | Passer un ticket à `Approuvé` (écriture du statut) | Refusé |
| SEC-T05 | MAN-001 | Approuver un ticket en attente | Autorisé et journalisé |
| SEC-T06 | EMP-001 | Supprimer son ticket soumis TCK-044 | Refusé |
| SEC-T07 | TECH-001 | Accéder au rapport global | Refusé |
| SEC-T08 | MAN-001 | Consulter rapport global | Autorisé |
| SEC-T09 | EMP-001 | `PATCH` OData direct passant son ticket de `En attente` à `Approuvé` | Refusé par le trigger, accès journalisé |
| SEC-T10 | EMP-002 | Lire TCK-012 avec un `$filter` OData contournant le filtre de la page | Aucune ligne renvoyée |
| SEC-T11 | Connexion A puis B | Écrire `USERID()` dans le journal depuis deux comptes | Deux identités distinctes (preuve de H2) |

**Preuves à garder** : captures de chaque compte, autorisations serveur/Codeunit, réponses refusées, traces d'audit, historique des exécutions de flux.
