# AssetCare — Mesures DAX (à copier dans Power BI Desktop)

> Importer les CSV et vérifier les types/relations avant de coller ces mesures. Les noms de colonnes utilisés ici correspondent exactement aux CSV dans `donnees/`.

```dax
Nombre équipements = DISTINCTCOUNT(equipements[AssetID])
```

```dax
Nombre tickets = COUNTROWS(tickets)
```

```dax
Tickets terminés =
CALCULATE(
    [Nombre tickets],
    tickets[Status] IN { "Résolu", "Clôturé" }
)
```

```dax
Tickets en attente =
CALCULATE(
    [Nombre tickets],
    tickets[Status] = "En attente d'approbation"
)
```

```dax
Taux de résolution =
DIVIDE([Tickets terminés], [Nombre tickets], 0)
```

```dax
Coût des interventions terminées =
CALCULATE(
    SUM(interventions[CostDT]),
    NOT ISBLANK(interventions[FinishedAt])
)
```

```dax
Nombre interventions terminées =
CALCULATE(
    COUNTROWS(interventions),
    NOT ISBLANK(interventions[FinishedAt])
)
```

```dax
Coût moyen par intervention terminée =
DIVIDE(
    [Coût des interventions terminées],
    [Nombre interventions terminées],
    0
)
```

```dax
Délai moyen de résolution (heures) =
AVERAGEX(
    FILTER(
        tickets,
        NOT ISBLANK(tickets[ResolvedAt]) &&
        NOT ISBLANK(tickets[CreatedAt]) &&
        tickets[Status] IN { "Résolu", "Clôturé" }
    ),
    DIVIDE(
        DATEDIFF(tickets[CreatedAt], tickets[ResolvedAt], MINUTE),
        60
    )
)
```

### Mise en forme

- `Taux de résolution` : pourcentage avec 1 décimale.
- Coûts : devise fictive DT/TND, 2 décimales.
- `Délai moyen de résolution (heures)` : 1 décimale.

### Note sur les filtres

`COUNTROWS(tickets)` compte aussi les brouillons. La mesure de coût dépend des relations et filtres actifs. Par exemple, filtrer les tickets par période de création répartit leurs coûts selon **la date de création du ticket**, pas nécessairement selon la date de réparation. Indiquer cette convention dans la documentation.
