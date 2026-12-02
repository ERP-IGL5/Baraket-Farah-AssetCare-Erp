# Scripts

Python 3, bibliothèque standard uniquement. À lancer **depuis la racine du dépôt**.

| Script | Rôle |
|---|---|
| `generer_donnees.py` | génère les 5 CSV fictifs de `powerbi/donnees/`, de façon reproductible |
| `verifier_donnees.py` | vérifie le jeu : clés uniques, références entre tables, cohérence des dates et des statuts |

```
python scripts/generer_donnees.py                               # sortie identique à chaque exécution
python scripts/generer_donnees.py --ref "2026-12-01 08:00:00"   # dates recalées avant une démo
python scripts/verifier_donnees.py
```

Avec `--ref`, toutes les dates sont calculées en arrière depuis la référence : les tickets « Haute » en attente depuis plus de 24 h (test de relance T08) le restent.
