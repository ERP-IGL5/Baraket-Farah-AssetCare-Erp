# Power Apps — application AssetCare (V0.5)

Application canevas tablette, six écrans, sur Dataverse. Détail fonctionnel : [docs/13](../docs/13-realisation-power-platform.md).

## Fichiers

| Fichier | Contenu |
|---|---|
| `AssetCare.msapp` | export de l'application (Studio : *Fichier → Enregistrer sous → Cet ordinateur*) — **à ajouter** |
| `ecrans/*.pa.yaml` | code source de référence des six écrans, lisible sur GitHub |
| `assetcare_donnees_demo.xlsx` | données de démonstration importées dans Dataverse |

La version exacte de l'application est celle du `.msapp` et de la solution (`../solution/`). Les fichiers `.pa.yaml` sont la version générée, avant les retouches faites dans Studio (appels des flux, `Refresh`, numérotation).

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

Voir [docs/13 §6](../docs/13-realisation-power-platform.md#6-limites-connues).
