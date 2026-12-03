# AssetCare — Cahier des charges fonctionnel (V1.0)

**État : version 1.0, réalisée sur Microsoft Dynamics 365 en cloud / Dataverse** (décision [D18](12-decisions-conception.md#10-décisions-de-la-version-10)).

## 1. Contexte et problème

Dans une entreprise fictive « TechNova », les signalements de pannes (PC, imprimantes, scanners, serveurs) sont dispersés entre appels et e-mails. Le responsable IT manque de visibilité sur les interventions ouvertes, leurs responsables et leur historique.

## 2. Objectif

Centraliser le parc d’équipements et le cycle de maintenance corrective : déclaration → validation → affectation → réparation → clôture. Fournir des rapports et des notifications automatiques tout en assurant la traçabilité.

## 3. Périmètre MVP

**Inclus** : catalogue d'équipements, consultation des matériels attribués, tickets de panne, pièces justificatives facultatives si l'architecture le permet, approbation/refus avec motif, affectation, suivi de l'intervention, clôture, rapport métier, 3 flux Power Automate.

**Exclus de la V1** : achats de pièces, facturation fournisseur, inventaire des pièces détachées, maintenance prédictive, géolocalisation, application mobile native, gestion comptable. Power BI : bonus seulement.

## 4. Rôles et droits

| Action | Employé | Responsable IT | Technicien |
|---|---|---|---|
| Consulter ses équipements | Oui | Tous | Équipements liés à ses interventions |
| Créer un ticket | Oui | Non (hors MVP) | Non (hors MVP) |
| Modifier / supprimer un ticket brouillon dont il est auteur | Oui | Non | Non |
| Consulter ses tickets | Oui | Tous | Tickets affectés |
| Approuver / refuser avec motif | Non | Oui | Non |
| Affecter un technicien | Non | Oui | Non |
| Lancer / documenter une intervention affectée | Non | Consultation | Oui |
| Clôturer un ticket résolu | Non | Oui | Non |
| Gérer le catalogue d’équipements | Non | Oui | Lecture limitée |
| Consulter les rapports globaux | Non | Oui | Non |

Les droits doivent être contrôlés côté serveur (rôles de sécurité et règles métier Dataverse), et pas seulement par masquage des écrans Power Apps.

## 5. Histoires utilisateur principales

- **US01** — En tant qu’employé, je veux consulter mes équipements pour sélectionner le bon matériel.
- **US02** — En tant qu’employé, je veux rédiger, modifier et supprimer mes brouillons de ticket.
- **US03** — En tant qu’employé, je veux soumettre une demande et suivre son statut.
- **US04** — En tant que responsable, je veux approuver ou refuser une demande avec motif.
- **US05** — En tant que responsable, je veux affecter un ticket approuvé à un technicien.
- **US06** — En tant que technicien, je veux retrouver mes tickets affectés et saisir mon compte rendu d'intervention.
- **US07** — En tant que responsable, je veux clôturer un ticket résolu après contrôle.
- **US08** — En tant qu’acteur concerné, je veux recevoir une notification sur les transitions importantes.
- **US09** — En tant que responsable, je veux consulter l’historique et un rapport des tickets.

## 6. Règles métier

- **RG01** — Un équipement possède un identifiant unique et doit exister avant qu’un ticket puisse lui être associé.
- **RG02** — Un ticket possède un identifiant unique généré ; la description et la priorité sont obligatoires.
- **RG03** — L’auteur ne consulte et ne modifie que ses tickets, sauf permission explicite.
- **RG04** — Modification et suppression possibles seulement en **Brouillon**, pour l’auteur autorisé.
- **RG05** — La soumission transforme « Brouillon » en « En attente d’approbation ».
- **RG06** — Seul le responsable autorisé approuve ou refuse ; un refus contient un motif.
- **RG07** — On ne peut affecter qu’un ticket **Approuvé** ; le technicien est identifié.
- **RG08** — Seul le technicien affecté fait progresser « Affecté → En cours → Résolu » et saisit un compte rendu.
- **RG09** — Seul le responsable clôture un ticket « Résolu ».
- **RG10** — Les statuts « Refusé » et « Clôturé » sont terminaux ; aucune modification métier ordinaire.
- **RG11** — Toute transition de statut est datée et traçable, avec acteur et motif si nécessaire.
- **RG12** — Les relances sont envoyées aux tickets ouverts selon une règle configurée (V1 : tickets haute priorité en attente depuis plus de 24 h), avec prévention des doublons d’envoi (contrôle dans le journal des tickets) et journalisation de chaque relance.
- **RG13** — Les données et identités de démonstration sont fictives ; aucune donnée réelle/confidentielle.
- **RG14** — L’état d’un équipement est « En réparation » tant qu’un de ses tickets est « En cours », sinon « Actif ».

## 7. Contraintes non fonctionnelles

- Affichage ergonomique pour mobile/tablette dans Power Apps.
- Autorisations contrôlées côté données/API, même si des éléments de l’UI sont cachés.
- Gestion des erreurs : aucune approbation ne doit apparaître réussie si Dataverse n’a pas confirmé l’écriture (blocs Try/Catch des flux, journalisation des erreurs).
- Historique des interventions consultable par le responsable et le technicien autorisé.
- Données de démonstration reproductibles ; documentation des limites et licences.

## 8. Exemples de critères de recette

| Test | Situation | Résultat attendu |
|---|---|---|
| T01 | Employé crée puis modifie un brouillon | Opération acceptée, auteur enregistré |
| T02 | Employé soumet un ticket complet | Statut « En attente d’approbation » |
| T03 | Technicien tente d’approuver un ticket | Accès refusé, y compris via la source de données |
| T04 | Responsable refuse sans motif | Action bloquée |
| T05 | Responsable approuve et assigne | Ticket devient « Affecté », technicien notifié |
| T06 | Technicien résout ; responsable clôture | Dates, acteurs et compte rendu conservés |
| T07 | Employé tente de supprimer un ticket soumis | Suppression refusée |
| T08 | Relance planifiée sur ticket haute priorité en retard | Une alerte envoyée et journalisée, pas de doublon |

## 9. Livrables visés

Objets ERP dans Dynamics 365 (tables Dataverse, règles métier, application pilotée par modèle), document de type Report (modèle Word, Power BI), app Power Apps (≥4 écrans), 3 flux Power Automate, API OData, rôles de sécurité, diagrammes, documentation, tests, GitHub et vidéo de 5–8 min. État de chaque livrable : [matrice des exigences](08-matrice-exigences.md).

## 10. Questions ouvertes

Les questions de conception sont tranchées : voir [`12-decisions-conception.md`](12-decisions-conception.md), en particulier D18 (plateforme Dynamics 365, confirmée par l'enseignant).

## 11. Extension — Bonus sécurité et Power BI

Le périmètre comprend **deux bonus** :

1. **Sécurité avancée par utilisateur** : employés limités à leurs tickets, techniciens à leurs interventions, responsables IT à l'organisation entière ; contrôles côté serveur par les rôles de sécurité et les règles métier Dataverse, y compris en cas d'accès direct par l'API. Réalisation et tests : [`09-securite-avancee.md`](09-securite-avancee.md).
2. **Power BI** : tableau de bord du responsable IT comportant volumes de tickets, taux de résolution, priorités, coûts et délais, connecté à Dataverse par l'API OData. Guide : [`10-powerbi-tableau-de-bord.md`](10-powerbi-tableau-de-bord.md).

Un **jeu de données fictif documenté** est également fourni et vérifiable localement : [`../tests/jeu-de-donnees.md`](../tests/jeu-de-donnees.md).

**Avancement :** les deux bonus sont réalisés et testés, y compris avec un second compte (voir [plan de tests](../tests/plan-de-tests.md), T09).
