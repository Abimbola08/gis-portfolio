"""
Regional Income Convergence in the United States, 1929-2009
============================================================
Spatial analysis of per-capita income across the 48 contiguous US states.

Questions addressed:
1. Have state incomes converged over time? (sigma convergence)
2. Is income spatially clustered, and has that clustering changed? (Moran's I)
3. Where are the persistent rich/poor clusters? (LISA / Local Moran)

Data: US Bureau of Economic Analysis per-capita income (via PySAL example
datasets), state boundaries from the US Census Bureau.

Author: Abim Ogungbire
Usage:  python analysis.py   (writes figures to ./outputs/)
"""

from pathlib import Path

import geopandas as gpd
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from esda.moran import Moran, Moran_Local
from libpysal.weights import Queen

HERE = Path(__file__).parent
DATA = HERE / "data"
OUT = HERE / "outputs"
OUT.mkdir(exist_ok=True)

SNAPSHOT_YEARS = ["1929", "1969", "2009"]


def load_data() -> gpd.GeoDataFrame:
    """Join state geometries to the income time series."""
    states = gpd.read_file(DATA / "us48_states.geojson")
    income = pd.read_csv(DATA / "state_income_1929_2009.csv")
    states["STATE_FIPS"] = states["STATE_FIPS"].astype(int)
    income["STATE_FIPS"] = income["STATE_FIPS"].astype(int)
    gdf = states.merge(income, on="STATE_FIPS")
    return gdf


def plot_relative_income_maps(gdf: gpd.GeoDataFrame) -> None:
    """Choropleths of income relative to the national mean."""
    fig, axes = plt.subplots(1, 3, figsize=(18, 5))
    for ax, year in zip(axes, SNAPSHOT_YEARS):
        rel = gdf[year] / gdf[year].mean()
        gdf.assign(rel=rel).plot(
            column="rel", cmap="RdYlGn", legend=True, ax=ax,
            scheme="quantiles", k=5, edgecolor="grey", linewidth=0.4,
        )
        ax.set_title(f"Per-capita income relative to US mean, {year}")
        ax.set_axis_off()
    fig.suptitle("US state incomes: the South catches up", fontsize=15)
    fig.tight_layout()
    fig.savefig(OUT / "01_relative_income_maps.png", dpi=150, bbox_inches="tight")
    plt.close(fig)


def plot_sigma_convergence(gdf: gpd.GeoDataFrame, years: list[str]) -> None:
    """Coefficient of variation of state incomes by year."""
    cv = [gdf[y].std() / gdf[y].mean() for y in years]
    fig, ax = plt.subplots(figsize=(9, 4.5))
    ax.plot([int(y) for y in years], cv, lw=2, color="#2166ac")
    ax.set_xlabel("Year")
    ax.set_ylabel("Coefficient of variation")
    ax.set_title("Sigma convergence: dispersion of state per-capita income, 1929-2009")
    ax.grid(alpha=0.3)
    fig.tight_layout()
    fig.savefig(OUT / "02_sigma_convergence.png", dpi=150)
    plt.close(fig)


def plot_morans_i(gdf: gpd.GeoDataFrame, w: Queen, years: list[str]) -> pd.DataFrame:
    """Global Moran's I for each year."""
    rows = []
    for y in years:
        m = Moran(gdf[y].values, w, permutations=999)
        rows.append({"year": int(y), "morans_I": m.I, "p_sim": m.p_sim})
    res = pd.DataFrame(rows)
    fig, ax = plt.subplots(figsize=(9, 4.5))
    ax.plot(res["year"], res["morans_I"], lw=2, color="#b2182b")
    ax.set_xlabel("Year")
    ax.set_ylabel("Moran's I")
    ax.set_title("Spatial autocorrelation of state income (Queen contiguity, 999 permutations)")
    ax.grid(alpha=0.3)
    fig.tight_layout()
    fig.savefig(OUT / "03_morans_i_over_time.png", dpi=150)
    plt.close(fig)
    res.to_csv(OUT / "morans_i_by_year.csv", index=False)
    return res


def plot_lisa_clusters(gdf: gpd.GeoDataFrame, w: Queen, year: str = "2009") -> None:
    """Local Moran (LISA) cluster map for a given year."""
    lisa = Moran_Local(gdf[year].values, w, permutations=999, seed=42)
    labels = np.array(["Not significant"] * len(gdf), dtype=object)
    sig = lisa.p_sim < 0.05
    quad = {1: "High-High", 2: "Low-High", 3: "Low-Low", 4: "High-Low"}
    for q, name in quad.items():
        labels[sig & (lisa.q == q)] = name
    colors = {
        "High-High": "#b2182b", "Low-Low": "#2166ac",
        "High-Low": "#ef8a62", "Low-High": "#67a9cf",
        "Not significant": "#e0e0e0",
    }
    from matplotlib.patches import Patch

    fig, ax = plt.subplots(figsize=(10, 6))
    handles = []
    for name, color in colors.items():
        subset = gdf[labels == name]
        if len(subset):
            subset.plot(ax=ax, color=color, edgecolor="grey", linewidth=0.4)
            handles.append(Patch(facecolor=color, edgecolor="grey", label=name))
    ax.legend(handles=handles, title=f"LISA clusters, {year} income",
              loc="lower left", fontsize=8)
    ax.set_title(f"Local spatial clusters of state per-capita income, {year} (p < 0.05)")
    ax.set_axis_off()
    fig.tight_layout()
    fig.savefig(OUT / "04_lisa_clusters_2009.png", dpi=150, bbox_inches="tight")
    plt.close(fig)
    gdf.assign(lisa_cluster=labels)[["STATE_NAME", "lisa_cluster"]].to_csv(
        OUT / "lisa_clusters_2009.csv", index=False
    )


def main() -> None:
    gdf = load_data()
    years = [c for c in gdf.columns if c.isdigit()]
    w = Queen.from_dataframe(gdf, use_index=False)
    w.transform = "r"

    plot_relative_income_maps(gdf)
    plot_sigma_convergence(gdf, years)
    res = plot_morans_i(gdf, w, years)
    plot_lisa_clusters(gdf, w, "2009")

    print("=== Summary ===")
    print(f"Years analysed: {years[0]}-{years[-1]} ({len(years)} years)")
    cv0 = gdf[years[0]].std() / gdf[years[0]].mean()
    cv1 = gdf[years[-1]].std() / gdf[years[-1]].mean()
    print(f"Income dispersion (CV): {cv0:.3f} -> {cv1:.3f}")
    print(f"Moran's I: {res.iloc[0].morans_I:.3f} ({years[0]}) -> "
          f"{res.iloc[-1].morans_I:.3f} ({years[-1]})")
    print(f"Outputs written to {OUT}")


if __name__ == "__main__":
    main()
