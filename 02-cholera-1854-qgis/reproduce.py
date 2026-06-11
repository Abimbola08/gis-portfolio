"""
The 1854 Broad Street Cholera Outbreak - Pump Catchment Analysis
================================================================
Python reproduction of the QGIS workflow documented in README.md.

Recreates John Snow's famous analysis: assign each cholera death to its
nearest water pump (Voronoi catchments), count deaths per catchment, and
show that one pump - Broad Street - accounts for the large majority.

Data: Digitised points from John Snow's 1854 map (via PySAL example
datasets): 324 death locations (with death counts per address), 13 public
water pumps, and the Soho street network.

Author: Abim Ogungbire
Usage:  python reproduce.py   (writes figures to ./outputs/)
"""

from pathlib import Path

import geopandas as gpd
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.lines import Line2D
from shapely.geometry import box
from shapely.ops import voronoi_diagram

HERE = Path(__file__).parent
DATA = HERE / "data"
OUT = HERE / "outputs"
OUT.mkdir(exist_ok=True)

# British National Grid - appropriate projected CRS for London (metres)
CRS_ANALYSIS = "EPSG:27700"


def load_layers():
    deaths = gpd.read_file(DATA / "cholera_deaths.geojson").to_crs(CRS_ANALYSIS)
    pumps = gpd.read_file(DATA / "water_pumps.geojson").to_crs(CRS_ANALYSIS)
    streets = gpd.read_file(DATA / "street_network.geojson").to_crs(CRS_ANALYSIS)
    return deaths, pumps, streets


def build_voronoi(pumps: gpd.GeoDataFrame, bounds) -> gpd.GeoDataFrame:
    """Voronoi catchment polygons around each pump, clipped to study area."""
    minx, miny, maxx, maxy = bounds
    pad = 100  # metres
    envelope = box(minx - pad, miny - pad, maxx + pad, maxy + pad)
    cells = voronoi_diagram(pumps.geometry.union_all(), envelope=envelope)
    cells = gpd.GeoDataFrame(geometry=list(cells.geoms), crs=pumps.crs)
    cells["geometry"] = cells.geometry.intersection(envelope)
    # attach pump id to each cell via spatial join
    cells = gpd.sjoin(cells, pumps[["pump_id", "geometry"]], predicate="contains")
    return cells.drop(columns="index_right")


def assign_deaths(deaths: gpd.GeoDataFrame, pumps: gpd.GeoDataFrame) -> gpd.GeoDataFrame:
    """Nearest-pump assignment + straight-line distance (QGIS: 'Join attributes by nearest')."""
    joined = gpd.sjoin_nearest(
        deaths, pumps[["pump_id", "geometry"]], distance_col="dist_to_pump_m"
    )
    return joined.drop(columns="index_right")


def main() -> None:
    deaths, pumps, streets = load_layers()
    total_deaths = int(deaths["Count"].sum())

    deaths = assign_deaths(deaths, pumps)
    cells = build_voronoi(pumps, deaths.total_bounds)

    per_pump = (
        deaths.groupby("pump_id")["Count"].sum()
        .reindex(pumps["pump_id"], fill_value=0)
        .rename("deaths")
        .reset_index()
    )
    per_pump["share_pct"] = 100 * per_pump["deaths"] / total_deaths
    per_pump = per_pump.sort_values("deaths", ascending=False)
    per_pump.to_csv(OUT / "deaths_per_pump_catchment.csv", index=False)

    top = per_pump.iloc[0]
    broad_id = top["pump_id"]
    print(f"Total recorded deaths: {total_deaths}")
    print(f"Deadliest catchment: pump {broad_id} (the Broad Street pump) - "
          f"{int(top['deaths'])} deaths ({top['share_pct']:.0f}% of all deaths)")
    mean_dist = deaths.loc[deaths.pump_id == broad_id, "dist_to_pump_m"].mean()
    print(f"Mean distance of those households to the pump: {mean_dist:.0f} m")

    # --- Map ---
    cells = cells.merge(per_pump, on="pump_id")
    fig, ax = plt.subplots(figsize=(11, 9))
    cells.plot(ax=ax, column="deaths", cmap="Reds", alpha=0.45,
               edgecolor="#888", linewidth=0.8, legend=True,
               legend_kwds={"label": "Deaths per pump catchment", "shrink": 0.7})
    streets.plot(ax=ax, color="#666", linewidth=0.6, alpha=0.7)
    deaths.plot(ax=ax, markersize=deaths["Count"] * 4, color="black", alpha=0.55)
    pumps.plot(ax=ax, color="#2166ac", marker="^", markersize=110,
               edgecolor="white", linewidth=1.2, zorder=5)
    broad = pumps[pumps.pump_id == broad_id]
    broad.plot(ax=ax, color="#d7191c", marker="^", markersize=160,
               edgecolor="white", linewidth=1.2, zorder=6)
    x, y = broad.geometry.iloc[0].x, broad.geometry.iloc[0].y
    ax.annotate("Broad Street pump", (x, y), xytext=(x + 60, y + 90),
                fontsize=11, fontweight="bold", color="#d7191c",
                arrowprops=dict(arrowstyle="->", color="#d7191c"))
    handles = [
        Line2D([], [], marker="o", ls="", color="black", alpha=0.6,
               label="Cholera deaths (size = count)"),
        Line2D([], [], marker="^", ls="", color="#2166ac", markersize=10,
               label="Water pump"),
        Line2D([], [], marker="^", ls="", color="#d7191c", markersize=11,
               label="Broad Street pump"),
    ]
    ax.legend(handles=handles, loc="lower right")
    ax.set_title("The 1854 Broad Street cholera outbreak:\n"
                 "deaths by nearest-pump (Voronoi) catchment, Soho, London",
                 fontsize=13)
    ax.set_axis_off()
    fig.tight_layout()
    fig.savefig(OUT / "01_pump_catchment_map.png", dpi=150, bbox_inches="tight")
    plt.close(fig)

    # --- Distance decay chart ---
    bsd = deaths[deaths.pump_id == broad_id]
    bins = np.arange(0, bsd.dist_to_pump_m.max() + 25, 25)
    grouped = bsd.groupby(np.digitize(bsd.dist_to_pump_m, bins))["Count"].sum()
    fig, ax = plt.subplots(figsize=(9, 4.5))
    ax.bar(bins[grouped.index - 1], grouped.values, width=22,
           color="#b2182b", alpha=0.85, align="edge")
    ax.set_xlabel("Distance from Broad Street pump (m)")
    ax.set_ylabel("Deaths")
    ax.set_title("Distance decay: deaths fall off sharply away from the pump")
    ax.grid(axis="y", alpha=0.3)
    fig.tight_layout()
    fig.savefig(OUT / "02_distance_decay.png", dpi=150)
    plt.close(fig)

    print(f"Outputs written to {OUT}")


if __name__ == "__main__":
    main()
