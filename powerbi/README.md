# AssetCare Power BI — prototype indépendant de NAV

## Contenu

- `donnees/` — 5 fichiers CSV UTF-8 **100 % fictifs**, cohérents par identifiants.
- `mesures_DAX.md` — mesures de base à créer manuellement dans Power BI Desktop.
- `../docs/10-powerbi-tableau-de-bord.md` — modèle, relations, choix visuels et feuille de route.

**Ce dossier ne contient pas encore de fichier `.pbix`** : il sera enregistré après la réalisation dans Power BI Desktop.

## Démarrage rapide

1. Dans Power BI Desktop, choisir **Obtenir les données → Texte/CSV**.
2. Charger `equipements.csv`, `tickets.csv` et `interventions.csv` ; les deux autres tables sont utiles pour des analyses ultérieures.
3. Convertir les colonnes temporelles en `Date/heure` et `CostDT` en nombre décimal.
4. Créer `equipements[AssetID]` → `tickets[AssetID]` et `tickets[TicketID]` → `interventions[TicketID]`, en **1 à plusieurs**, sens unique.
5. Ajouter les mesures DAX, puis disposer les visuels (KPI, histogrammes et courbe temporelle).
6. Exécuter `python scripts/verifier_donnees.py` **depuis la racine du dépôt** pour contrôler le jeu d'essai avant import.

Pour les **dates nulles** dans les CSV, laisser les cellules vides ; ne pas utiliser `01/01/1900` comme substitut.

## Sécurité

Ce prototype est exclusivement destiné à un responsable IT avec des données fictives. Publier un dashboard ne crée pas automatiquement le filtrage des tickets dans NAV. Si le tableau devait être diffusé aux employés, créer et tester des règles d'accès au jeu de données Power BI en complément des permissions NAV.
