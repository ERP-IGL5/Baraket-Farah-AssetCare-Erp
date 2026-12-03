# Jeu de données de test AssetCare — dictionnaire et conventions

Données **100 % fictives**, générées de façon déterministe par [`scripts/generer_donnees.py`](../scripts/generer_donnees.py) (seed 42). Destinées au prototype Power BI et à la préparation du bonus *jeu de données documenté*.

## Fichiers

| Fichier | Clé | Dépendances |
|---|---|---|
| `powerbi/donnees/utilisateurs.csv` | UserID | Rôles EMPLOYE, TECHNICIEN, RESPONSABLE_IT |
| `powerbi/donnees/equipements.csv` | AssetID | AssignedUserID → utilisateurs |
| `powerbi/donnees/tickets.csv` | TicketID | AssetID, RequesterID, ApproverID, AssignedTechnicianID |
| `powerbi/donnees/interventions.csv` | InterventionID | TicketID, TechnicianID |
| `powerbi/donnees/historique_statuts.csv` | EventID | TicketID, ActorID |

## Convention de types

- Identifiants : chaîne (ne pas supprimer les zéros de gauche).
- Date/heure : format `YYYY-MM-DD HH:MM:SS`, sans fuseau horaire (heure de démonstration). Vide = pas encore atteint l'étape.
- Coût : `CostDT`, nombre décimal avec un point, en monnaie fictive DT.
- États : `Brouillon`, `En attente d'approbation`, `Refusé`, `Approuvé`, `Affecté`, `En cours`, `Résolu`, `Clôturé`.
- Priorités : `Basse`, `Normale`, `Haute`.
- États d'équipement : `Actif`, `En réparation` (un équipement est « En réparation » tant que son ticket est `En cours`).
- Authentification : seules des identités fictives sont enregistrées ; aucun mot de passe ni jeton.

## Contrôle

Depuis la racine du dépôt :

```sh
python scripts/verifier_donnees.py
```

Le script contrôle les clés uniques, les références, les rôles du technicien, les statuts, les dates, les coûts et quelques invariants. **Ce n'est pas un test des rôles de sécurité Dataverse**.

## Précautions

- Le rapport Power BI lit Dataverse par l'API OData ; les cinq CSV de `powerbi/donnees` servent de jeu de test hors ligne.
- Conserver ce jeu synthétique pour des tests reproductibles ; ne jamais l'assimiler à un export de Dataverse.

## Régénérer le jeu

```sh
python scripts/generer_donnees.py                               # référence fixe : sortie identique à chaque exécution
python scripts/generer_donnees.py --ref "2026-12-01 08:00:00"   # dates recalées sur « maintenant » avant une démo
python scripts/verifier_donnees.py --ref "2026-12-01 08:00:00"
```

Les dates sont calculées **en arrière** depuis la référence : les tickets « Haute » en retard le restent. Le validateur contrôle aussi les transitions d'états (docs/03), la cohérence historique / statut courant et l'état des équipements.

## Cas de test repérés (seed 42, référence par défaut)

| Test | Donnée |
|---|---|
| SEC-T01, T02, T10 | `TCK-012`, demandeur `EMP-001` ; lecteur interdit `EMP-002` |
| SEC-T03 | `TECH-001` tente de modifier `TCK-004` (affecté à un autre technicien) |
| SEC-T06 | `EMP-001` tente de supprimer `TCK-044` (déjà soumis) |
| T08 / MET-07 | `TCK-003` et `TCK-027` : Haute, en attente > 24 h → **relance attendue** ; `TCK-039` : Haute, < 24 h → **pas de relance** ; 2ᵉ exécution du flux : aucun doublon |

Ces identifiants changent si le générateur ou le seed changent : relancer `verifier_donnees.py`, qui liste les tickets de test de la relance.
