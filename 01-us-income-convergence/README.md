# Regional Income Convergence in the United States, 1929–2009

Exploratory spatial data analysis (ESDA) of per-capita income across the 48 contiguous
US states over 81 years, asking: **have American regional incomes converged, and is income
spatially clustered?**

![Relative income maps](outputs/01_relative_income_maps.png)

## Findings

- **Strong sigma convergence.** The coefficient of variation of state incomes fell from
  **0.36 (1929) to 0.15 (2009)** — state incomes are far more equal today than during the
  Depression era. Most of the convergence happened before 1980.
- **Income is spatially clustered — and stays that way.** Global Moran's I (Queen
  contiguity, 999 permutations) declines from **0.63 to 0.43** but remains strongly
  significant in every year: rich states neighbour rich states.
- **Persistent clusters.** LISA (Local Moran) analysis for 2009 identifies a significant
  **High-High cluster in the Northeast** (NY, PA, MA, CT, NJ, MD, DE) and a **Low-Low
  cluster across the South** (TX through GA), echoing patterns visible since 1929.

![LISA clusters](outputs/04_lisa_clusters_2009.png)

## Methods

Choropleth mapping (quantile classification), sigma convergence (coefficient of variation),
global spatial autocorrelation (Moran's I with permutation inference), and local indicators
of spatial association (LISA cluster typology), using GeoPandas, libpysal, and esda.

## Data

- `data/state_income_1929_2009.csv` — BEA per-capita income by state, 1929–2009
  (via the [PySAL example datasets](https://pysal.org/libpysal/))
- `data/us48_states.geojson` — US Census state boundaries (48 contiguous states)

## Run it

```bash
pip install -r ../requirements.txt
python analysis.py
```

Outputs (4 figures + 2 CSV tables) are written to `outputs/`.
