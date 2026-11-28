# AssetCare — Plan de tests V0.2

## État

- **Prêt hors ligne** : validation des CSV via le script `scripts/verifier_donnees.py` ; elle ne teste pas NAV ni la sécurité réseau.
- **À faire avec l'environnement** : tests de rôles réels, autorisation API, Power Apps, les trois flux et Power BI relié à NAV.

## Scénarios métier

| ID | Scénario | Résultat attendu |
|---|---|---|
| MET-01 | L'employé crée/modifie/supprime son brouillon | OK ; historique conforme |
| MET-02 | Il soumet son brouillon | Statut "En attente d'approbation" |
| MET-03 | Responsable approuve et affecte | Statut "Affecté", technicien informé |
| MET-04 | Technicien résout et renseigne le coût | Rapport et dates conservés |
| MET-05 | Responsable clôture | Ticket clôturé, demandeur notifié |
| MET-06 | Responsable refuse sans motif | Erreur métier, refus non enregistré |
| MET-07 | Ticket urgent en retard (`TCK-003`, `TCK-027`) | Une seule relance, journalisée ; `TCK-039` (< 24 h) non relancé ; 2ᵉ exécution : aucun doublon |

## Tests sécurité prioritaires

Exécuter les `SEC-T01` à `SEC-T11` détaillés dans `docs/09-securite-avancee.md`. **Un filtrage visuel Power Apps ne suffit pas** : faire aussi l'essai au niveau Web Services ou des actions serveur publiées.

## Tests du bonus Power BI

- BI-01 : chaque relation a des clés existantes, sans doublon côté dimension.
- BI-02 : `Tickets terminés` exclut les tickets refusés.
- BI-03 : les durées de résolution ne sont jamais négatives.
- BI-04 : la somme des coûts des interventions terminées correspond au CSV.
- BI-05 : filtres prioritaires et périodes fonctionnent sans chemin relationnel ambigu.
- BI-06 : tableau Power BI ne révèle pas les données d'autres utilisateurs s'il est diffusé hors responsable IT (à mettre en œuvre uniquement si nécessaire).

## Preuves

Pour chaque test intégré, consigner : acteur, date, scénario, étapes, résultat obtenu, résultat attendu, capture et statut (pass/fail). Ne jamais écrire de vrais identifiants ou mots de passe dans GitHub.

## Résultats V0.5 (Dataverse, 28/11/2026)

Constatés par l'étudiante dans l'environnement `ERP`. **Statut « constaté » = observé, capture à joindre** dans `powerautomate/captures/` ou `docs/captures/`.

| ID | Scénario | Statut |
|---|---|---|
| MET-01 | Brouillon créé puis soumis depuis Mes tickets | Constaté |
| MET-02 | Soumission : statut « En attente », demande d'approbation reçue par e-mail | Constaté |
| — | Approbation : statut « Approuvé », date et approbateur écrits par le flux 1 | Constaté |
| — | Refus avec motif : statut « Refusé », motif visible, e-mail au demandeur | Constaté |
| MET-03 | Affectation, notification au technicien | À capturer |
| MET-04 | Résolution avec compte rendu et coût | À capturer |
| MET-05 | Clôture, demandeur notifié | À capturer |
| MET-06 (T04) | Refus sans motif : rien n'est écrit, ticket en attente, ligne Erreur | À exécuter |
| MET-07 (T08) | Relance : 1ʳᵉ exécution = relance journalisée ; 2ᵉ = aucun doublon | À exécuter |
| — | Erreur volontaire (TicketID inexistant) : ligne Erreur dans le Journal | À exécuter |
| — | Changement de rôle (mode démonstration) : menu et listes adaptés | Constaté |
| — | Plafond de 3 tickets actifs : bouton « Complet » | À exécuter |

Les tests de sécurité `SEC-T*` restent liés à NAV (non réalisés).
