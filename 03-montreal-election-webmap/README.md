# 2013 Montreal Mayoral Election — Interactive Web Map

An interactive Leaflet map (built with Python/folium) of the 2013 Montreal mayoral
election across all 58 electoral districts.

**[Open `index.html`](index.html)** in any browser — no server needed. If the repo is
published with GitHub Pages, the map is live at `https://<user>.github.io/<repo>/03-montreal-election-webmap/`.

## Features

- Districts coloured by **winning candidate** (Coderre / Bergeron / Joly), with hover
  highlighting and tooltips
- **Click popups** with the full vote breakdown (counts and percentages) per district
- Toggleable **margin-of-victory choropleth** layer to show how contested each district was
- Layer control, custom legend, light basemap (CARTO Positron)

## Result summary

| Candidate | Districts won | City-wide votes |
|---|---|---|
| Denis Coderre | 29 | 147,697 |
| Mélanie Joly | 14 | 120,018 |
| Richard Bergeron | 14 | 112,704 |

Coderre won the mayoralty with a plurality; the map shows his support concentrated in the
north and east of the island, with Bergeron strongest in the central boroughs.

## Data

Real district boundaries and results for the 2013 election, distributed with
[Plotly's open sample datasets](https://plotly.com/python-api-reference/generated/plotly.express.data.html)
(`data/montreal_districts.geojson`, `data/election_2013_results.csv`).

## Rebuild

```bash
pip install -r ../requirements.txt
python build_map.py
```
