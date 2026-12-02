<p align="center">
  <img src="docs/assets/assetcare-logo-clair.png" width="96" alt="Logo AssetCare">
</p>

<h1 align="center">AssetCare</h1>

<p align="center">
  <b>Gestion des pannes d'équipements et des interventions de maintenance</b><br>
  Power Apps · Power Automate · Dataverse · Microsoft Dynamics NAV
</p>

<p align="center">
  Projet ERP — IGL5, Faculté des Sciences de Tunis
</p>

---

## Le problème

Dans une entreprise, une panne d'ordinateur, d'imprimante ou de serveur se signale souvent par téléphone ou par un message perdu. Personne ne sait qui la traite, depuis quand elle attend, ni combien coûtent les réparations.

**AssetCare** remplace ces échanges par un circuit unique : l'employé déclare la panne, le responsable IT la valide et l'affecte, le technicien la répare et documente son intervention. Chaque étape est tracée, notifiée et relancée si elle traîne.

## Aperçu

<p align="center">
  <img src="powerapps/captures/app-canevas/employe-1-accueil.png" width="49%" alt="Accueil employé">
  <img src="powerapps/captures/app-canevas/employe-3-nouveau-ticket.png" width="49%" alt="Nouveau ticket">
  <img src="powerapps/captures/app-canevas/responsable-it-4-a-valider-et-affecter.png" width="49%" alt="À valider et affecter">
  <img src="powerapps/captures/app-canevas/technicien-1-mes-interventions.png" width="49%" alt="Mes interventions">
</p>

Toutes les captures : [application](powerapps/README.md#captures) · [flux et e-mails](powerautomate/README.md#preuves).

## Fonctionnalités

### 👤 Employé
- Consulter **ses équipements** et signaler une panne en un clic.
- Créer un ticket : équipement, priorité (Basse, Normale, Haute), description.
- Enregistrer un **brouillon** ou **soumettre** directement pour approbation.
- Suivre **ses tickets** par statut, avec l'historique des dates et le **motif** en cas de refus.
- Recevoir un e-mail quand le ticket est refusé, résolu ou clôturé.

### 🛠️ Responsable IT
- Recevoir les **demandes d'approbation** dans Outlook, Teams ou le centre Approbations, et approuver ou refuser avec un motif obligatoire.
- **Affecter** un technicien avec une répartition équilibrée :
  - techniciens triés du moins au plus chargé, avec un badge *Recommandé* ;
  - plafond de **3 tickets actifs** par technicien ;
  - bouton **« Au moins chargé »** pour affecter en un clic ;
  - tickets à affecter triés par priorité.
- **Clôturer** les tickets résolus.
- Voir le parc complet et tous les tickets.

### 🔧 Technicien
- Voir **ses interventions** (tickets affectés ou en cours).
- **Démarrer** une intervention, rédiger le **compte rendu**, saisir le **coût**, puis **marquer comme résolu**.

### ⚙️ Automatisations
| Flux | Déclenchement | Rôle |
|---|---|---|
| **Approbation** | à la soumission d'un ticket | vérifie le statut, envoie la demande aux responsables, enregistre la décision |
| **Notification** | à chaque changement important | prévient la bonne personne par e-mail, selon l'événement |
| **Relance** | chaque jour à 08:00 | relance les tickets urgents en attente depuis plus de 24 h, sans jamais envoyer deux fois la même relance |

## Cycle de vie d'un ticket

```mermaid
stateDiagram-v2
    [*] --> Brouillon : l'employé enregistre
    Brouillon --> EnAttente : l'employé soumet
    [*] --> EnAttente : l'employé soumet
    EnAttente --> Approuvé : le responsable approuve
    EnAttente --> Refusé : le responsable refuse (motif obligatoire)
    Approuvé --> Affecté : le responsable affecte un technicien
    Affecté --> EnCours : le technicien démarre
    EnCours --> Résolu : le technicien termine
    Résolu --> Clôturé : le responsable clôture
    Refusé --> [*]
    Clôturé --> [*]
    EnAttente : En attente d'approbation
    EnCours : En cours
```

| Événement | Personne notifiée |
|---|---|
| Soumis | responsables (demande d'approbation) |
| Refusé | employé, avec le motif |
| Affecté | technicien |
| Résolu | responsables et employé |
| Clôturé | employé |
| Urgent en retard (plus de 24 h) | responsables (relance quotidienne) |

## Architecture

```mermaid
flowchart LR
    U([Employé · Technicien · Responsable IT]) --> APP[Power Apps<br/>application canevas]
    APP -- lecture / écriture --> DV[(Dataverse<br/>Users · Assets · Tickets<br/>Interventions · Journal)]
    APP -- lance --> F1[Flux 1<br/>Approbation]
    APP -- lance --> F2[Flux 2<br/>Notification]
    F1 -- flux enfant --> F2
    SCH([Chaque jour 08:00]) --> F3[Flux 3<br/>Relance]
    F1 & F2 & F3 --> DV
    F1 -. Approbations .-> M[Outlook · Teams]
    F2 & F3 -. e-mails .-> M
    DV -. cible .-> NAV[(Dynamics NAV 2018<br/>objets, Report, OData)]
```

- **Dataverse** sert de base au prototype. Les tables sont reliées par des identifiants fonctionnels (`TCK-`, `AST-`, `EMP-`), comme les codes de NAV, pour que la bascule vers **Dynamics NAV** ne réécrive pas l'application.
- Toute erreur d'un flux est **journalisée** dans la table `Journal`, avec une alerte par e-mail (blocs *Try/Catch*).

## Technologies

| Domaine | Outil |
|---|---|
| Interface | Power Apps (canevas, responsive, Power Fx) |
| Données | Microsoft Dataverse |
| Automatisation | Power Automate (Approbations, Office 365 Outlook, Dataverse) |
| ERP cible | Microsoft Dynamics NAV 2018 |
| Tableau de bord | Power BI (prototype : données fictives et mesures DAX) |
| Suivi | GitHub Projects, Issues, pull requests |

## Installation

**Prérequis :** un environnement Power Platform avec Dataverse, et une licence couvrant les connecteurs Premium pour le flux planifié.

1. **Importer la solution** : sur make.powerapps.com, *Solutions → Importer une solution*, puis le fichier de [`solution/`](solution/). L'application, les trois flux et les cinq tables sont installés ensemble.
2. **Valider les connexions** (Dataverse, Office 365 Outlook, Approbations) proposées pendant l'import.
3. **Charger les données de démonstration** depuis [`powerapps/assetcare_donnees_demo.xlsx`](powerapps/assetcare_donnees_demo.xlsx), et mettre de vraies adresses e-mail sur les utilisateurs de test pour recevoir les notifications.
4. **Activer les trois flux** dans la solution.
5. Ouvrir l'application. En mode démonstration, les boutons de l'accueil permettent de passer d'un rôle à l'autre.

Installation détaillée et méthode manuelle : [`powerapps/README.md`](powerapps/README.md) et [`powerautomate/README.md`](powerautomate/README.md).

## Structure du dépôt

```
assetcare-projet-erp/
├── solution/            Solution Power Platform exportée (.zip) — version de référence
├── powerapps/
│   ├── ecrans/          Code des six écrans (.pa.yaml)
│   ├── modeles-word/    Modèle Word de la fiche d'intervention
│   ├── captures/        app-canevas/ (par rôle) et app-gestion/ (formulaires, Word)
│   └── assetcare_donnees_demo.xlsx
├── powerautomate/
│   ├── flux/            Définitions JSON des trois flux
│   ├── email/           Modèle HTML et aperçus des e-mails reçus
│   └── captures/        Concepteur des flux
├── powerbi/             Tableau de bord (.pbix), données fictives, mesures DAX
├── nav/                 Objets Dynamics NAV (prévu)
├── docs/
│   ├── 01…13-*.md       Cahier des charges, modélisation, décisions, réalisation
│   ├── diagrammes/      Images UML + sources/ (PlantUML, draw.io, Graphviz, Excalidraw)
│   ├── captures/        Kanban GitHub, rôles de sécurité
│   ├── assets/          Logos
│   └── exemples/        CSV d'exemple
├── tests/               Plan de tests, jeu de données documenté
├── scripts/             Générateur et vérificateur du jeu de données
├── rapport/             Rapport final et cahier des charges (PDF)
└── presentation/        Support de soutenance
```

Chaque dossier a son propre `README.md`.

## Documentation

| Thème | Document |
|---|---|
| Besoin et périmètre | [Cahier des charges](docs/01-cahier-des-charges.md) |
| Acteurs et cas d'utilisation | [Cas d'utilisation](docs/02-cas-utilisation.md) |
| Processus et règles de gestion | [Processus métier](docs/03-processus-metier.md) |
| Données | [Modèle de données](docs/04-modele-donnees.md) |
| Architecture | [Architecture](docs/05-architecture-previsionnelle.md) |
| Choix et justifications | [Décisions de conception et de réalisation](docs/12-decisions-conception.md) |
| Ce qui a été construit | [Réalisation Power Platform](docs/13-realisation-power-platform.md) |
| Tests | [Plan et résultats](tests/plan-de-tests.md) · [Jeu de données](tests/jeu-de-donnees.md) |
| Sécurité avancée | [Conception](docs/09-securite-avancee.md) |
| Power BI | [Tableau de bord](docs/10-powerbi-tableau-de-bord.md) |
| Conformité aux consignes | [Matrice des exigences](docs/08-matrice-exigences.md) |
| Organisation | [GitHub et Kanban](docs/06-github-kanban.md) · [Backlog](docs/07-backlog-issues.md) |

## Limites connues

- Les règles de sécurité sont appliquées par l'application et les flux. Un accès direct à la base n'y est pas soumis : la protection côté serveur est prévue dans NAV.
- Le mode démonstration permet de prendre n'importe quel rôle. Il est à désactiver hors démonstration.
- Les données sont **fictives**. Ne pas utiliser de données réelles ou confidentielles.

Détails : [docs/13 §6](docs/13-realisation-power-platform.md#6-limites-connues).

## Auteur

**Farah Baraket** — étudiante IGL5, Faculté des Sciences de Tunis, Université de Tunis El Manar.
