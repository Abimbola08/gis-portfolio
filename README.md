# GIS Portfolio — Abim Ogungbire

Three end-to-end spatial analysis projects demonstrating the core toolkit of a GIS analyst:
exploratory spatial statistics in Python, documented QGIS workflows, and interactive web
mapping. Every project uses **real open data** and is **fully reproducible** — clone the
repo, install the requirements, run the scripts.

📧 abimbolaogungbire@gmail.com

| # | Project | Skills | Stack |
|---|---|---|---|
| 1 | [US Income Convergence, 1929–2009](01-us-income-convergence/) | Choropleth mapping, Moran's I, LISA cluster analysis, convergence statistics | GeoPandas, esda, libpysal, matplotlib |
| 2 | [The 1854 Broad Street Cholera Outbreak](02-cholera-1854-qgis/) | Voronoi catchments, nearest-facility joins, KDE hotspots, CRS handling, QGIS symbology & layouts | QGIS 3.x, GeoPandas, Shapely |
| 3 | [2013 Montreal Election Web Map](03-montreal-election-webmap/) | Interactive choropleths, popups/tooltips, layer controls, web publishing | folium / Leaflet.js |

## Highlights

**1 — Spatial statistics.** State per-capita incomes converged sharply over 80 years
(CV 0.36 → 0.15) yet remain spatially clustered (Moran's I 0.63 → 0.43, p < 0.001), with a
persistent high-income Northeast cluster and low-income Southern cluster.

**2 — QGIS methodology.** A modern recreation of John Snow's 1854 analysis: Voronoi pump
catchments show **68% of cholera deaths fell in a single pump's catchment** (Broad Street),
with deaths decaying sharply with distance. Includes step-by-step QGIS Processing workflow,
`.qml` style files, and a Python reproduction script.

**3 — Web mapping.** A self-contained interactive Leaflet map of 58 electoral districts —
winner choropleth, vote-breakdown popups, and a toggleable margin-of-victory layer. Works
offline; GitHub Pages ready.

## Quick start

```bash
git clone <this-repo>
cd gis-portfolio
pip install -r requirements.txt

python 01-us-income-convergence/analysis.py
python 02-cholera-1854-qgis/reproduce.py
python 03-montreal-election-webmap/build_map.py   # then open index.html
```

Python ≥ 3.10. Project 2 can alternatively be reproduced entirely in QGIS following its README.

## Data sources & licensing

All datasets are open: US BEA income and Census boundaries and the digitised John Snow map
layers via the [PySAL example datasets](https://pysal.org/libpysal/), and 2013 Montreal
election results via [Plotly's sample datasets](https://plotly.com/python/) (MIT). Code is
released under the MIT License.
