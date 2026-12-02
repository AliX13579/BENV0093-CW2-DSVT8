"""Shared settings for the CW2 notebooks: paths, CRS, grid, seed, plot style, brief constants.
Every notebook starts with `from cw2_config import *` so no path or number is typed twice."""
from pathlib import Path
import numpy as np, pandas as pd, geopandas as gpd, matplotlib.pyplot as plt

# Paths (notebooks sit in the CW2 folder)
BASE = Path(__file__).resolve().parent
RAW1 = BASE / "data_raw" / "cw1"                # reused CW1 inputs, copied inside CW2 so the repo is self-contained
if not RAW1.exists():                           # until they are copied, read them from the CW1 folder
    RAW1 = BASE.parent / "CW1" / "data_raw"
RAW2 = BASE / "data_raw"                        # new CW2 inputs
OUT  = BASE / "data_py"                         # processed layers
FIG  = BASE / "figures"                         # 300 dpi PNG figures
for p in (RAW2, OUT, FIG):
    p.mkdir(exist_ok=True)

# Spatial settings
CRS = "EPSG:27700"      # British National Grid
RES = 250               # grid cell size, metres

# Randomness
SEED = 42
rng = np.random.default_rng(SEED)

# Plot style
plt.rcParams.update({"font.family": ["Arial", "DejaVu Sans"],   # falls back if Arial is missing
                     "font.size": 9, "savefig.dpi": 300, "savefig.bbox": "tight"})

# Brief constants (BENV0093 coursework page)
N_SITES, CAP_MW = 20, 500                       # 20 farms x 500 MW = 10 GW
PRICE    = 103                                  # USD/MWh
CAPEX_MW = 2e6                                  # USD per MW
GRID     = 590                                  # USD per MW per km of grid connection
R, N_YEARS = 0.05, 25                           # discount rate, project life (years)
PC = np.array([0, 0, 0, 102, 257, 471, 750, 1194, 1713, 2227, 2465, 2500, 2500, 2500, 2500,
               2500, 2500, 2500, 2500, 2500, 2500, 2500, 2500, 2400, 2250])   # kW, 0-24 m/s
V = np.arange(len(PC))

def log(step, before, after, note=""):
    """Print one cleaning-log line (paste into CW2_Notes)."""
    print(f"{step:<38}{before:>8} -> {after:<8}{note}")

def savefig(fig, name):
    """Save a figure to FIG as 300 dpi PNG."""
    fig.savefig(FIG / f"{name}.png")
    print("saved", FIG / f"{name}.png")
