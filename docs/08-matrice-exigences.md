# AssetCare — Matrice de conformité au projet ERP

**Attention :** « prévu » n’indique pas « réalisé ». Cette matrice est une aide de cadrage.

| Exigence professeur | Réponse prévue | Preuve attendue | État |
|---|---|---|---|
| Processus complet et 2+ rôles | Ticket : employé / responsable / technicien | Diagrammes + scénario | Conçu V0.3 |
| Modélisation métier | Cas d'utilisation UML + diagramme d'activité à couloirs + ER | `docs/` | Conçu V0.3 |
| NAV paramètres, séries, permissions | Identifiants, catalogue, rôles | Captures et configuration | À faire |
| 3+ objets personnalisés | Tables Asset/Ticket/Intervention, Codeunit | Exports `.txt/.fob/.al` adaptés | À faire |
| NAV Report | Résumé des tickets et coûts | Report exporté + capture | À faire |
| NAV OData/SOAP | Publication contrôlée du référentiel et des tickets | Test API | À faire |
| Power Apps : 4+ écrans | Accueil, équipements, déclaration, tickets, validation, interventions | `.msapp` + captures | **Réalisé V0.5** (6 écrans, Dataverse) — `.msapp` et captures à joindre |
| CRUD | Équipements autorisés + brouillons de ticket | Tests de rôles et statuts | **Réalisé V0.5** — création, brouillon, soumission, affectation, résolution, clôture |
| 3 flux Power Automate | Approbation / notification / relance | Exports + historique d'exécution | **Réalisé V0.5** — solution exportée et historiques à joindre |
| Run after, conditions, boucles, variables | Flux 1–3, notamment la relance | Captures du designer + tests | **Réalisé V0.5** — Try/Catch, `Basculer`, boucles, compteur, anti-doublon |
| GitHub/Kanban/Issues/PR | 5 statuts, 18 Issues, branches, PR | Lien de dépôt | Préparé, non créé |
| Documentation + vidéo 5–8 min | Guide + rapport + démonstration | Fichiers finaux | À faire |
| Bonus sécurité avancée | Restriction de lecture/écriture selon utilisateur et rôle côté NAV/API | Matrice + tests multi-comptes | Conçu V0.3 — non implémenté ; hypothèses H2–H4 à prouver au POC |
| Bonus Power BI | KPIs maintenance, coûts, délais ; jeu fictif et DAX | `.pbix`, captures, relations et résultats | Données et conception prêtes — `.pbix` à créer |
| Bonus jeu de données de test documenté | 5 CSV synthétiques, dictionnaire, validateur | `tests/jeu-de-donnees.md` + commande Python | Préparé V0.2 — intégration future |
