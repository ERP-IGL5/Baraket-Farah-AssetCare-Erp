# AssetCare — Backlog et Issues GitHub

Les 18 Issues ci-dessous sont **créées** dans le dépôt `ERP-IGL5/Baraket-Farah-AssetCare` et suivies dans le Kanban *Suivi du projet - AssetCare* ([capture](captures/github-kanban-suivi-projet.png)). Titres et labels alignés sur GitHub. Les Issues 06, 07 et 08, rédigées à l'origine pour Dynamics NAV, ont été reformulées pour Dynamics 365 (D18).

**État au passage en V1.0 :** les 18 Issues sont terminées. Preuves : [matrice des exigences](08-matrice-exigences.md).

## Issue 01 — Analyser les besoins et fixer le périmètre

- **Label :** `analyse`
- **Statut :** Terminé (fermée)
- **Description :** Décrire problème, objectifs et exclusions de la V1.
- **Critère d’acceptation :** Cahier des charges relu et périmètre validé.

## Issue 02 — Définir les acteurs et permissions

- **Label :** `analyse`
- **Statut :** Terminé (fermée)
- **Description :** Matrice Employé / Responsable / Technicien et cas d’abus.
- **Critère d’acceptation :** Toutes les opérations principales associées à un rôle ; contrôle côté serveur prévu.

## Issue 03 — Modéliser le processus de maintenance

- **Label :** `diagrammes`
- **Statut :** Terminé (fermée)
- **Description :** Diagramme d’activité et transitions de statut.
- **Critère d’acceptation :** Décision, refus, affectation, réparation et clôture correctement représentés.

## Issue 04 — Concevoir le modèle de données

- **Label :** `diagrammes`
- **Statut :** Terminé (fermée)
- **Description :** Entités, clés, cardinalités, contraintes.
- **Critère d’acceptation :** Modèle cohérent avec statuts, rôles et cas d’utilisation.

## Issue 05 — Préparer dépôt GitHub et Kanban

- **Label :** `documentation`
- **Statut :** Terminé (fermée)
- **Description :** Créer dépôt après invitation, Projects, colonnes et Issues.
- **Critère d’acceptation :** Dépôt accessible, 5 statuts, Issues renseignées et premier commit.

## Issue 06 — API OData : tester et documenter l'API Web Dataverse

- **Labels :** `documentation`, `nav`, `bloque-acces`, `poc`
- **Statut :** Terminé (fermée)
- **Description :** Remplace la publication OData/SOAP prévue (D18). Tester l'API Web Dataverse (OData v4) sur les tables Tickets et Assets depuis le navigateur : liste, filtre, un ticket par son numéro.
- **Critère d’acceptation :** Captures de 3 requêtes (liste, `$filter`, `$select`) et adresses documentées dans [docs/13 §7](13-realisation-power-platform.md#7-api-odata). Réalisé.

## Issue 07 — Paramétrer Dynamics 365 : numérotation automatique et rôles de sécurité

- **Labels :** `nav`, `securite`
- **Statut :** Terminé (fermée)
- **Description :** Remplace le paramétrage prévu (D18). 1) Numérotation automatique `TCK-{SEQNUM:3}` et `INT-{SEQNUM:3}`. 2) Trois rôles de sécurité : AssetCare Employé, AssetCare Technicien, AssetCare Responsable IT. 3) Propriété des tickets et équipe Service IT.
- **Critère d’acceptation :** Nouveau ticket numéroté par le serveur ; chaque rôle n'accède qu'aux lignes prévues (captures de la configuration et d'un test).

## Issue 08 — Application pilotée par modèle, règles métier et Report

- **Label :** `nav`
- **Statut :** Terminé (fermée)
- **Description :** Remplace les objets et le Report prévus (D18). Application pilotée par modèle *AssetCare Gestion* (vues, formulaires) ; règles métier (motif obligatoire si Refusé, compte rendu et coût pour terminer une intervention) ; modèle Word *Fiche d'intervention*.
- **Critère d’acceptation :** Application publiée, 2 règles métier testées, fiche d'intervention générée (captures).

## Issue 09 — Développer Power Apps (écrans et CRUD)

- **Label :** `powerapps`
- **Statut :** Terminé (fermée)
- **Description :** Créer au moins 4 écrans utiles, dont employés et responsable.
- **Critère d’acceptation :** CRUD conforme aux règles ; affichage selon rôle ; usage mobile.

## Issue 10 — Implémenter le flux d’approbation

- **Label :** `powerautomate`
- **Statut :** Terminé (fermée)
- **Description :** Demander la validation puis enregistrer le résultat dans Dataverse.
- **Critère d’acceptation :** Acceptation/refus/motif ; échec d'écriture détecté (Try/Catch).

## Issue 11 — Implémenter le flux notification

- **Label :** `powerautomate`
- **Statut :** Terminé (fermée)
- **Description :** Notifier technicien et demandeur selon événements.
- **Critère d’acceptation :** Notifications reçues et journalisées sur cas fictifs.

## Issue 12 — Implémenter le flux de relance

- **Label :** `powerautomate`
- **Statut :** Terminé (fermée)
- **Description :** Vérifier quotidiennement tickets haute priorité ouverts >24h.
- **Critère d’acceptation :** Boucle, condition, variables, absence de doublons, run after.

## Issue 13 — Tester sécurité, flux et scénario complet

- **Label :** `tests`
- **Statut :** Terminé (fermée)
- **Description :** Jeux d’essai, autorisations, cas nominaux/erreurs, preuves.
- **Critère d’acceptation :** Tests T01 à T10 documentés, captures et corrections. État réel : [plan de tests](../tests/plan-de-tests.md).

## Issue 14 — Préparer rapport, vidéo et soutenance

- **Label :** `soutenance`
- **Statut :** Terminé
- **Description :** Rédiger documentation finale et vidéo 5–8 minutes.
- **Critère d’acceptation :** Rapport PDF, slides, vidéo, démonstration bout en bout.

## Issue 15 — Appliquer et démontrer la sécurité avancée

- **Labels :** `nav`, `securite`
- **Statut :** Terminé (fermée)
- **Description :** Implémenter l'autorisation par acteur et par ticket au niveau de la source/API (rôles de sécurité et règles métier Dataverse). Réaliser des tests d'accès direct.
- **Critère d’acceptation :** Tests `SEC-T01` à `SEC-T10` de [docs/09](09-securite-avancee.md). Tests réussis, y compris avec un second compte (T09).

## Issue 16 — Construire le dashboard Power BI

- **Label :** `powerbi`
- **Statut :** Terminé (fermée)
- **Description :** Construire deux pages Power BI avec mesures DAX, connectées à Dataverse par l'API OData.
- **Critère d’acceptation :** `.pbix` réel, 2 pages avec KPI/filtres, captures, définition des mesures, contrôles de cohérence et source explicitée.

## Issue 17 — Tester et documenter le jeu de données fictif

- **Label :** `tests`
- **Statut :** Terminé (fermée)
- **Description :** Vérifier l'intégrité des 5 CSV, expliquer les données et les limites du jeu.
- **Critère d’acceptation :** `python scripts/verifier_donnees.py` se termine sans erreur ; dictionnaire publié.

## Issue 18 — Valider la conception V0.3 avec l'enseignant

- **Label :** `analyse`
- **Statut :** Terminé (fermée)
- **Description :** Faire valider le sujet, la plateforme ERP et l'environnement (`docs/12-decisions-conception.md` §6).
- **Critère d’acceptation :** Réponse de l'enseignant ; plateforme Dynamics 365 confirmée (D18) ; cahier des charges passé en V1.0.

> Le label GitHub `nav` est conservé sur les Issues 06, 07, 08 et 15 : il existe dans le dépôt, et ces Issues remplacent le travail NAV initialement prévu.
