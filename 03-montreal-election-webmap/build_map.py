"""
2013 Montreal Mayoral Election - Interactive Web Map
====================================================
Builds an interactive Leaflet map (via folium) of the 2013 Montreal mayoral
election: 58 electoral districts coloured by winning candidate, with vote
breakdowns in popups and a toggleable margin-of-victory choropleth.

Data: real district-level results and boundaries for the 2013 election
(distributed with Plotly's open sample datasets).

Author: Abim Ogungbire
Usage:  python build_map.py   (writes index.html)
"""

import json
from pathlib import Path

import folium
import geopandas as gpd
import pandas as pd

HERE = Path(__file__).parent
DATA = HERE / "data"

CANDIDATE_COLORS = {
    "Coderre": "#1f77b4",   # Équipe Denis Coderre
    "Bergeron": "#2ca02c",  # Projet Montréal
    "Joly": "#d62728",      # Vrai changement
}


def load_data() -> gpd.GeoDataFrame:
    gj = json.load(open(DATA / "montreal_districts.geojson", encoding="utf-8"))
    districts = gpd.GeoDataFrame.from_features(gj["features"], crs="EPSG:4326")
    results = pd.read_csv(DATA / "election_2013_results.csv")
    gdf = districts.merge(results, on="district")
    # margin of victory (percentage points over runner-up)
    cands = list(CANDIDATE_COLORS)
    votes = gdf[cands]
    top2 = votes.apply(lambda r: r.nlargest(2).values, axis=1, result_type="expand")
    gdf["margin_pct"] = (100 * (top2[0] - top2[1]) / gdf["total"]).round(1)
    for c in cands:
        gdf[f"{c}_pct"] = (100 * gdf[c] / gdf["total"]).round(1)
    return gdf


def popup_html(row) -> str:
    rows = "".join(
        f"<tr><td style='color:{CANDIDATE_COLORS[c]};font-weight:bold'>{c}</td>"
        f"<td align='right'>{row[c]:,}</td>"
        f"<td align='right'>{row[f'{c}_pct']}%</td></tr>"
        for c in CANDIDATE_COLORS
    )
    return (
        f"<b>{row['district']}</b><br>"
        f"Winner: <b style='color:{CANDIDATE_COLORS[row['winner']]}'>{row['winner']}</b>"
        f" ({row['result']})<br>"
        f"<table style='font-size:12px'>{rows}"
        f"<tr><td>Total</td><td align='right'>{row['total']:,}</td><td></td></tr></table>"
    )


def main() -> None:
    gdf = load_data()
    center = gdf.geometry.union_all().centroid
    m = folium.Map(location=[center.y, center.x], zoom_start=11,
                   tiles="cartodbpositron")

    # Layer 1: winner by district
    winner_fg = folium.FeatureGroup(name="Winner by district", show=True)
    for _, row in gdf.iterrows():
        folium.GeoJson(
            row.geometry.__geo_interface__,
            style_function=(lambda r: lambda _x: {
                "fillColor": CANDIDATE_COLORS[r["winner"]],
                "color": "white", "weight": 1, "fillOpacity": 0.65,
            })(row),
            highlight_function=lambda _x: {"weight": 3, "fillOpacity": 0.85},
            tooltip=f"{row['district']} — {row['winner']}",
            popup=folium.Popup(popup_html(row), max_width=260),
        ).add_to(winner_fg)
    winner_fg.add_to(m)

    # Layer 2: margin-of-victory choropleth
    folium.Choropleth(
        geo_data=json.loads(gdf.to_json()),
        data=gdf, columns=["district", "margin_pct"],
        key_on="feature.properties.district",
        fill_color="PuBu", fill_opacity=0.75, line_opacity=0.4,
        legend_name="Margin of victory (pct points)",
        name="Margin of victory",
        show=False,
    ).add_to(m)

    folium.LayerControl(collapsed=False).add_to(m)

    # Legend for candidate colours
    legend_items = "".join(
        f"<div><span style='background:{c};width:12px;height:12px;"
        f"display:inline-block;margin-right:6px'></span>{name}</div>"
        for name, c in CANDIDATE_COLORS.items()
    )
    m.get_root().html.add_child(folium.Element(
        f"""<div style="position:fixed;bottom:24px;left:12px;z-index:9999;
        background:white;padding:10px 14px;border-radius:6px;
        box-shadow:0 1px 5px rgba(0,0,0,.4);font:13px sans-serif">
        <b>2013 Montreal mayoral election</b><br>
        <span style="font-size:11px;color:#555">winner by district — click a
        district for the vote breakdown</span><br>{legend_items}</div>"""
    ))

    out = HERE / "index.html"
    m.save(str(out))

    won = gdf["winner"].value_counts()
    print("Districts won:", dict(won))
    print(f"City-wide totals: " +
          ", ".join(f"{c}: {gdf[c].sum():,}" for c in CANDIDATE_COLORS))
    print(f"Map written to {out}")


if __name__ == "__main__":
    main()
