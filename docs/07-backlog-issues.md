# AssetCare — Backlog prêt pour GitHub Issues

Les titres ci-dessous sont des **propositions**, pas des Issues réellement créées.

**Date limite : non communiquée.** À remplir pour chaque Issue lors de la planification ; ne pas inventer une date.

## Issue 01 — Analyser les besoins et fixer le périmètre

- **Label :** `analyse`
- **Statut conseillé :** À faire
- **Date limite :** À définir
- **Description :** Décrire problème, objectifs et exclusions de la V1.
- **Critère d’acceptation :** Cahier des charges relu et périmètre validé.
- **Checklist :** [ ] Réaliser  [ ] Vérifier  [ ] Ajouter les preuves  [ ] Mettre à jour le README

## Issue 02 — Définir les acteurs et permissions

- **Label :** `analyse`
- **Statut conseillé :** À faire
- **Date limite :** À définir
- **Description :** Matrice Employé / Responsable / Technicien et cas d’abus.
- **Critère d’acceptation :** Toutes les opérations principales associées à un rôle ; contrôle côté NAV prévu.
- **Checklist :** [ ] Réaliser  [ ] Vérifier  [ ] Ajouter les preuves  [ ] Mettre à jour le README

## Issue 03 — Modéliser le processus de maintenance

- **Label :** `diagrammes`
- **Statut conseillé :** À faire
- **Date limite :** À définir
- **Description :** Diagramme d’activité et transitions de statut.
- **Critère d’acceptation :** Décision, refus, affectation, réparation et clôture correctement représentés.
- **Checklist :** [ ] Réaliser  [ ] Vérifier  [ ] Ajouter les preuves  [ ] Mettre à jour le README

## Issue 04 — Concevoir le modèle de données

- **Label :** `diagrammes`
- **Statut conseillé :** À faire
- **Date limite :** À définir
- **Description :** Entités, clés, cardinalités, contraintes.
- **Critère d’acceptation :** Modèle cohérent avec statuts, rôles et cas d’utilisation.
- **Checklist :** [ ] Réaliser  [ ] Vérifier  [ ] Ajouter les preuves  [ ] Mettre à jour le README

## Issue 05 — Préparer dépôt GitHub et Kanban

- **Label :** `documentation`
- **Statut conseillé :** Backlog
- **Date limite :** À définir
- **Description :** Créer dépôt après invitation, Projects, colonnes et Issues.
- **Critère d’acceptation :** Dépôt accessible, 5 statuts, Issues renseignées et premier commit.
- **Checklist :** [ ] Réaliser  [ ] Vérifier  [ ] Ajouter les preuves  [ ] Mettre à jour le README

## Issue 06 — POC technique : valider l’environnement NAV et Power Platform

- **Label :** `bloque-acces`
- **Statut conseillé :** Backlog
- **Date limite :** À définir
- **Description :** Prouver les hypothèses H1 à H7 de `docs/12-decisions-conception.md` §3 : OData via connecteur, identités distinctes (`USERID()`), filtre non contournable, trigger refusant un `PATCH` direct, écriture par `SVC-FLOW`, licences.
- **Critère d’acceptation :** H1 à H5 prouvées avec captures dans `docs/poc/`, ou plan de repli retenu et écrit.
- **Checklist :** [ ] Réaliser  [ ] Vérifier  [ ] Ajouter les preuves  [ ] Mettre à jour le README

## Issue 07 — Paramétrer NAV et données de base

- **Label :** `nav`
- **Statut conseillé :** Backlog
- **Date limite :** À définir
- **Description :** Rôles, séries de numéros, tables standard et données fictives.
- **Critère d’acceptation :** Données créées ; contrôle des autorisations démontré.
- **Checklist :** [ ] Réaliser  [ ] Vérifier  [ ] Ajouter les preuves  [ ] Mettre à jour le README

## Issue 08 — Développer les objets NAV et Report

- **Label :** `nav`
- **Statut conseillé :** Backlog
- **Date limite :** À définir
- **Description :** Tables, Pages, Codeunit, Report et publication Web Services.
- **Critère d’acceptation :** ≥3 objets custom + Report + opérations testées.
- **Checklist :** [ ] Réaliser  [ ] Vérifier  [ ] Ajouter les preuves  [ ] Mettre à jour le README

## Issue 09 — Développer Power Apps (écrans et CRUD)

- **Label :** `powerapps`
- **Statut conseillé :** Backlog
- **Date limite :** À définir
- **Description :** Créer au moins 4 écrans utiles, dont employés et responsable.
- **Critère d’acceptation :** CRUD conforme aux règles ; affichage selon rôle ; usage mobile.
- **Checklist :** [ ] Réaliser  [ ] Vérifier  [ ] Ajouter les preuves  [ ] Mettre à jour le README

## Issue 10 — Implémenter le flux d’approbation

- **Label :** `powerautomate`
- **Statut conseillé :** Backlog
- **Date limite :** À définir
- **Description :** Demander validation puis enregistrer le résultat dans NAV.
- **Critère d’acceptation :** Acceptation/refus/motif ; échec de synchro détecté.
- **Checklist :** [ ] Réaliser  [ ] Vérifier  [ ] Ajouter les preuves  [ ] Mettre à jour le README

## Issue 11 — Implémenter le flux notification

- **Label :** `powerautomate`
- **Statut conseillé :** Backlog
- **Date limite :** À définir
- **Description :** Notifier technicien et demandeur selon événements.
- **Critère d’acceptation :** Notifications reçues et journalisées sur cas fictifs.
- **Checklist :** [ ] Réaliser  [ ] Vérifier  [ ] Ajouter les preuves  [ ] Mettre à jour le README

## Issue 12 — Implémenter le flux de relance

- **Label :** `powerautomate`
- **Statut conseillé :** Backlog
- **Date limite :** À définir
- **Description :** Vérifier quotidiennement tickets haute priorité ouverts >24h.
- **Critère d’acceptation :** Boucle, condition, variables, absence de doublons, run after.
- **Checklist :** [ ] Réaliser  [ ] Vérifier  [ ] Ajouter les preuves  [ ] Mettre à jour le README

## Issue 13 — Tester sécurité, flux et scénario complet

- **Label :** `tests`
- **Statut conseillé :** Backlog
- **Date limite :** À définir
- **Description :** Jeux d’essai, autorisations, cas nominaux/erreurs, preuves.
- **Critère d’acceptation :** Tests T01 à T08 documentés, captures et corrections.
- **Checklist :** [ ] Réaliser  [ ] Vérifier  [ ] Ajouter les preuves  [ ] Mettre à jour le README

## Issue 14 — Préparer rapport, vidéo et soutenance

- **Label :** `soutenance`
- **Statut conseillé :** Backlog
- **Date limite :** À définir
- **Description :** Rédiger documentation finale et vidéo 5–8 minutes.
- **Critère d’acceptation :** Rapport PDF, slides, vidéo, démonstration bout en bout.
- **Checklist :** [ ] Réaliser  [ ] Vérifier  [ ] Ajouter les preuves  [ ] Mettre à jour le README

## Issue 15 — Appliquer et démontrer la sécurité avancée

- **Label :** `securite`
- **Statut conseillé :** Backlog (conception prête, implémentation bloquée par l'accès NAV)
- **Date limite :** À définir
- **Description :** Implémenter l'autorisation par acteur et par ticket au niveau de la source/API. Réaliser des tests d'accès direct.
- **Critère d’acceptation :** Tous les tests `SEC-T01` à `SEC-T08` passent, preuves d'accès refusés incluses.
- **Checklist :** [ ] Implémenter [ ] Exécuter les tests [ ] Documenter preuves [ ] Mettre à jour README

## Issue 16 — Construire le dashboard Power BI

- **Label :** `powerbi`
- **Statut conseillé :** À faire (prototype CSV hors ligne)
- **Date limite :** À définir
- **Description :** Construire deux pages Power BI avec les données fictives et mesures DAX ; relier aux données NAV lorsque disponible.
- **Critère d’acceptation :** `.pbix` réel, 2 pages avec KPI/filtres, captures, définition des mesures, contrôles de cohérence et source explicitée.
- **Checklist :** [ ] Importer CSV [ ] Créer modèle et mesures [ ] Construire visuels [ ] Vérifier chiffres [ ] Documenter le raccordement NAV

## Issue 17 — Tester et documenter le jeu de données fictif

- **Label :** `tests`
- **Statut conseillé :** À faire
- **Date limite :** À définir
- **Description :** Vérifier l'intégrité des 5 CSV, expliquer les données et les limites du prototype.
- **Critère d’acceptation :** `python scripts/verifier_donnees.py` se termine sans erreur ; dictionnaire publié.
- **Checklist :** [ ] Exécuter [ ] Relire [ ] Committer les résultats et documentation

## Issue 18 — Valider la conception V0.3 avec l'enseignant

- **Label :** `analyse`
- **Statut conseillé :** À faire
- **Date limite :** À définir
- **Description :** Faire valider le sujet, la version NAV acceptée (NAV 2017/2018 ou Business Central), l'environnement fourni et la date de remise (`docs/12-decisions-conception.md` §6).
- **Critère d’acceptation :** Réponse écrite de l'enseignant ; cahier des charges passé en V1.0 ; liste §7 de `docs/12` cochée.
- **Checklist :** [ ] Envoyer les questions  [ ] Intégrer la réponse  [ ] Passer le cahier en V1.0  [ ] Mettre à jour le README
