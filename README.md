# Onshore wind siting and financial appraisal – Great Britain

Code for the BENV0093 coursework 2 report: where to build 20 × 500 MW onshore wind farms, and whether they pay.

## Run order

Run the notebooks top to bottom, in this order. Every notebook starts with `from cw2_config import *` (paths, CRS, grid, seed, brief constants).

| Notebook | What it does | Main outputs |
|---|---|---|
| `01_CW1_workflow_in_Python.ipynb` | CW1 workflow rebuilt in Python (reference only) | – |
| `02_Q1.ipynb` | REPD cleaning, status map, onshore vs offshore density, Moran's I and LISA | Report Figures 1–3 |
| `03_data_criteria.ipynb` | Load layers, 250 m GB grid, wind surface by IDW, exclusion mask, criteria scored 1–5 | Figures 5–6, `excluded.npy`, `scores.npz` |
| `04_ahp_index.ipynb` | AHP weights and consistency, weight sensitivity, suitability index, ROC validation | Figure 7, Figure A1, `index.npy` |
| `05_sites.ipynb` | 16 km windows, 20 sites (centres ≥ 16 km apart), per-country cap variant | Figure 8, Figure A2, `sites.gpkg`, `tableA_shortlist_by_country.csv` |
| `06_finance.ipynb` | Capacity factor (Rayleigh, calibrated to DUKES), NPV, LCOE, tornado, break-even, full-cost case and reinforcement estimate (Step 8c) | Figure 9, `table6_finance.csv` |
| `07_grid_network.ipynb` | Transmission lines as a network: route to large substations, most-used lines, Scotland–England boundary | Figure A3, `tableA_grid_network.csv` |

The Monte Carlo cell at the end of notebook 06 is kept for reference and is not used in the report.

## Environment

Python 3.11 with numpy, pandas, geopandas, rasterio, rioxarray, xarray, netCDF4, scipy, scikit-learn, esda, libpysal, networkx, matplotlib, matplotlib-scalebar. Notebook 01 (reference only) also needs rasterstats and splot. Random seed 42.

## Data

Raw data are not included (size and licences). Sources and versions are listed in the report (Table A1). Place downloads in `data_raw/` as named in notebook 03, Step 2. The small result tables and the 20 sites are in `data_py/`.

CRS: EPSG:27700 (British National Grid). Grid: 250 m.
