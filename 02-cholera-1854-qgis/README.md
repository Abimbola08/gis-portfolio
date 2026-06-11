# The 1854 Broad Street Cholera Outbreak — QGIS Spatial Epidemiology Workflow

A recreation of John Snow's foundational spatial analysis using modern GIS methods.
In 1854, Snow mapped cholera deaths in Soho, London, and traced the outbreak to a single
contaminated water pump on Broad Street — arguably the birth of spatial epidemiology.

This project reproduces that finding with Voronoi catchment analysis and nearest-facility
assignment, documented as a step-by-step **QGIS workflow** with a Python reproduction script.

![Pump catchment map](outputs/01_pump_catchment_map.png)

## Key result

| Metric | Value |
|---|---|
| Recorded deaths | 392 (324 address points) |
| Deaths in the Broad Street pump catchment | **266 (68%)** |
| Next-deadliest catchment | 37 (9%) |
| Mean distance of affected households to the pump | 93 m |

Deaths fall off sharply with distance from the pump (see `outputs/02_distance_decay.png`) —
strong evidence for a point-source outbreak.

## Data

| File | Features | Description |
|---|---|---|
| `data/cholera_deaths.geojson` | 324 points | Death locations, `Count` = deaths per address |
| `data/water_pumps.geojson` | 13 points | Public water pumps |
| `data/street_network.geojson` | 118 lines | Soho street network |

Source: digitised from John Snow's 1854 map, distributed with the
[PySAL example datasets](https://pysal.org/libpysal/api.html). Delivered CRS: EPSG:3857.

## QGIS workflow (3.x)

1. **Load & reproject.** Add the three GeoJSON layers. Reproject all to **EPSG:27700**
   (British National Grid) — a metric CRS is required for distance analysis
   (*Vector > Data Management > Reproject Layer*).
2. **Style.** Apply the included `.qml` files (*Layer Properties > Symbology > Style > Load Style*):
   graduated point sizes by death count, triangles for pumps.
3. **Voronoi catchments.** *Processing > Vector geometry > Voronoi polygons* on the pumps
   layer (buffer region ~20%). Each polygon is the area closer to that pump than to any other.
4. **Assign deaths to nearest pump.** *Processing > Vector general > Join attributes by
   nearest* (deaths ← pumps, k = 1, add distance field `dist_to_pump_m`).
5. **Aggregate.** *Processing > Vector analysis > Statistics by categories* — sum of `Count`
   grouped by `pump_id`. Join the totals back to the Voronoi layer.
6. **Hotspot visual check.** *Processing > Interpolation > Heatmap (KDE)* on deaths
   (weight = `Count`, radius ≈ 75 m) to confirm the density peak sits on Broad Street.
7. **Layout.** Compose the final map (catchments shaded by death total, proportional death
   points, labelled Broad Street pump) in the QGIS Print Layout; export at 150 dpi.

## Reproduce in Python

The same analysis is scripted in [`reproduce.py`](reproduce.py)
(GeoPandas + Shapely `voronoi_diagram` + `sjoin_nearest`), which generated the figures in
`outputs/`:

```bash
pip install -r ../requirements.txt
python reproduce.py
```

## Skills demonstrated

CRS selection and reprojection, Voronoi/catchment analysis, nearest-facility spatial joins,
KDE hotspot mapping, graduated/categorised symbology (`.qml`), QGIS Processing Toolbox,
cartographic layout, and scripted reproducibility with GeoPandas.
