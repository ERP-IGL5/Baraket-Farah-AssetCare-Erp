# Power Apps — applications AssetCare (V1.0)

Deux applications sur Dataverse (Dynamics 365) : l'**application canevas** *AssetCare* (tablette, six écrans) et l'**application pilotée par modèle** *AssetCare Gestion* (vues, formulaire Ticket à 3 onglets, Journal, modèles Word). Détail fonctionnel : [docs/13](../docs/13-realisation-power-platform.md).

## Fichiers

| Fichier | Contenu |
|---|---|
| `ecrans/*.pa.yaml` | code source de référence des six écrans, lisible sur GitHub |
| `assetcare_donnees_demo.xlsx` | données de démonstration importées dans Dataverse |
| `modeles-word/fiche-intervention.docx` | modèle Word *Fiche d'intervention*, utilisé depuis l'application de gestion |
| `captures/app-canevas/` | captures de l'application canevas, par rôle |
| `captures/app-gestion/` | captures de l'application pilotée par modèle *AssetCare Gestion* |

La version exacte de l'application est celle de la solution (`../solution/`, qui contient le `.msapp`). Les fichiers `.pa.yaml` sont la version générée, avant les retouches faites dans Studio (appels des flux, `Refresh`, numérotation).

## Captures

### Application canevas (`captures/app-canevas/`)

| Rôle | Capture | Écran |
|---|---|---|
| Employé | `employe-1-accueil.png` | accueil : compteurs, actions rapides, choix du rôle de démonstration |
| Employé | `employe-2-mes-equipements.png` | ses équipements, bouton *Signaler* |
| Employé | `employe-3-nouveau-ticket.png` | choix de l'équipement, priorité, description, brouillon ou soumission |
| Technicien | `technicien-1-mes-interventions.png` | tickets affectés, compte rendu, coût, démarrage |
| Responsable IT | `responsable-it-1-accueil.png` | accueil : tickets en cours, en attente, à clôturer |
| Responsable IT | `responsable-it-2-equipements.png` | parc complet (80 équipements) |
| Responsable IT | `responsable-it-3-tous-les-tickets.png` | tous les tickets, filtrés par statut |
| Responsable IT | `responsable-it-4-a-valider-et-affecter.png` | en attente, à affecter (technicien le moins chargé), à clôturer |

<p>
  <img src="captures/app-canevas/employe-3-nouveau-ticket.png" width="49%" alt="Nouveau ticket">
  <img src="captures/app-canevas/responsable-it-4-a-valider-et-affecter.png" width="49%" alt="À valider et affecter">
</p>

### Application de gestion (`captures/app-gestion/`)

| Capture | Contenu |
|---|---|
| `ticket-formulaire-1-demande.png` | formulaire Ticket, onglet *Demande* |
| `ticket-formulaire-2-decision-affectation.png` | onglet *Décision et affectation* |
| `ticket-formulaire-3-resolution.png` | onglet *Résolution* |
| `interventions-liste-modeles-word.png` | liste des interventions et menu des modèles Word |
| `fiche-intervention-generee.png` | fiche d'intervention INT-001 générée depuis le modèle Word |

## Installer

**Méthode recommandée :** *Solutions → Importer* le fichier de `../solution/`. Tables, application et flux arrivent ensemble ; il reste à valider les connexions.

**Méthode manuelle (écrans seuls) :**
1. *Paramètres → Affichage* : désactiver **Mettre à l'échelle pour s'adapter**.
2. Ajouter les tables `Users`, `Assets`, `Tickets`, `Interventions`.
3. `App.OnStart` :
   ```
   Set(gModeDemo; true);;
   Set(gMoi; Coalesce(
       LookUp(Users; Lower(Email) = Lower(User().Email));
       First(Users)))
   ```
4. Importer le média `assetcare-logo-clair` (`../docs/assets/`).
5. Coller le contenu de chaque fichier `ecrans/*.pa.yaml` : *arborescence → ⋯ sur un écran → Coller*.

Le code collé utilise la **syntaxe anglaise** (`,` entre arguments, `;` entre instructions) ; Studio l'affiche ensuite en syntaxe française (`;` et `;;`).

## Démonstration

En aperçu (F5), les boutons **Employé / Technicien / Responsable IT** de l'accueil changent de rôle. Mettre `gModeDemo` à `false` pour la version réelle et retirer `First(Users)` de `OnStart`.

## Limites

Voir [docs/13 §10](../docs/13-realisation-power-platform.md#10-limites-et-perspectives).
