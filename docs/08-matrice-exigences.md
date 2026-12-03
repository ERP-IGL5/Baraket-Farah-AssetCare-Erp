# AssetCare — Matrice de conformité au projet ERP (V1.0)

**Statuts :** **Fait** = réalisé et vérifié. Les numéros d'issue renvoient au dépôt GitHub `ERP-IGL5/Baraket-Farah-AssetCare`. Les exigences initialement formulées pour Dynamics NAV sont évaluées sur leur équivalent Dynamics 365 ([D18](12-decisions-conception.md#10-décisions-de-la-version-10)).

| Exigence professeur | Réponse réalisée | Preuve | Issue | Statut |
|---|---|---|---|---|
| Processus complet et 2+ rôles | Ticket : employé / responsable IT / technicien, 8 statuts | [docs/03](03-processus-metier.md), [docs/13 §9](13-realisation-power-platform.md#9-cycle-de-vie-réalisé), captures [`app-canevas/`](../powerapps/captures/app-canevas/) | #1, #2, #3 | **Fait** |
| Modélisation métier | Cas d'utilisation UML, diagramme d'activité à couloirs, modèle de données | [docs/02](02-cas-utilisation.md), [docs/03](03-processus-metier.md), [docs/04](04-modele-donnees.md), [`diagrammes/`](diagrammes/) | #3, #4 | **Fait** |
| Paramétrage ERP : séries de numéros, permissions | Numérotation automatique `TCK-` / `INT-` ; 3 rôles de sécurité Dataverse | [docs/13 §1-§2](13-realisation-power-platform.md#2-rôles-de-sécurité), [`securite-roles-power-platform.png`](captures/securite-roles-power-platform.png) | #7 | **Fait** |
| 3+ objets personnalisés | 5 tables Dataverse, 2 règles métier, application *AssetCare Gestion* (vues, formulaire à 3 onglets) | [`solution/`](../solution/), captures [`app-gestion/`](../powerapps/captures/app-gestion/) | #8 | **Fait** |
| Report | Modèle Word *Fiche d'intervention* ; rapport Power BI | [`fiche-intervention-generee.png`](../powerapps/captures/app-gestion/fiche-intervention-generee.png), [`AssetCare.pbix`](../powerbi/AssetCare.pbix) | #8, #16 | **Fait** |
| Web Services / OData | API Web Dataverse OData v4, consommée par Power BI | [docs/13 §7](13-realisation-power-platform.md#7-api-odata), [`AssetCare.pbix`](../powerbi/AssetCare.pbix) ; test T10 | #6 | **Fait** |
| Power Apps : 4+ écrans | 6 écrans canevas + application pilotée par modèle | [`ecrans/`](../powerapps/ecrans/), captures [`app-canevas/`](../powerapps/captures/app-canevas/) | #9 | **Fait** |
| CRUD | Création, brouillon, soumission, affectation, résolution, clôture ; suppression interdite par les rôles | [docs/13 §4](13-realisation-power-platform.md#4-applications), [plan de tests](../tests/plan-de-tests.md) T01-T07 | #9 | **Fait** |
| 3 flux Power Automate | Approbation / notification / relance | [`powerautomate/`](../powerautomate/README.md), captures et aperçus d'e-mails | #10, #11, #12 | **Fait** |
| Run after, conditions, boucles, variables | Try/Catch, `Basculer`, boucles, compteur, anti-doublon par le Journal | [`flux1-approbation-try-catch.png`](../powerautomate/captures/flux1-approbation-try-catch.png), [`flux2-…`](../powerautomate/captures/flux2-notification-1-commutateur.png), [docs/13 §5](13-realisation-power-platform.md#5-flux-power-automate) | #10, #11, #12 | **Fait** |
| GitHub / Kanban / Issues / PR | Dépôt d'organisation, Kanban à 5 statuts, 18 Issues | [`github-kanban-suivi-projet.png`](captures/github-kanban-suivi-projet.png), [docs/07](07-backlog-issues.md) | #5 | **Fait** |
| Documentation + vidéo 5-8 min | Documentation, rapport PDF, support de soutenance | [`rapport/`](../rapport/README.md), [`presentation/`](../presentation/README.md) ; vidéo de démonstration | #14 | **Fait** |
| Bonus sécurité avancée | Rôles Dataverse (lecture de ses propres tickets, organisation pour le responsable, aucune suppression) + règles métier serveur | [docs/09](09-securite-avancee.md), [`securite-roles-power-platform.png`](captures/securite-roles-power-platform.png) | #15 | **Fait** — test multi-comptes T09 réussi |
| Bonus Power BI | Rapport Desktop connecté à Dataverse par OData, mesures DAX | [`AssetCare.pbix`](../powerbi/AssetCare.pbix), [`mesures_DAX.md`](../powerbi/mesures_DAX.md) | #16 | **Fait** — non publié (service en ligne non activé) |
| Bonus jeu de données de test documenté | 5 CSV synthétiques, dictionnaire, générateur et validateur | [`tests/jeu-de-donnees.md`](../tests/jeu-de-donnees.md), [`scripts/`](../scripts/README.md) | #17 | **Fait** |
