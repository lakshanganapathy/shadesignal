from pathlib import Path

import geopandas as gpd
import pandas as pd
from rasterstats import zonal_stats


BASE_DIR = Path(__file__).resolve().parent
RAW_DIR = BASE_DIR / "raw"
OUTPUT_DIR = BASE_DIR / "processed"

OUTPUT_DIR.mkdir(exist_ok=True)

TRACT_FILE = RAW_DIR / "tl_2022_04_tract.shp"
CANOPY_FILE = RAW_DIR / "arizona_tree_canopy_2022.tif"

OUTPUT_FILE = OUTPUT_DIR / "canopy_by_tract.csv"


print("Reading Arizona census tracts...")

tracts = gpd.read_file(TRACT_FILE)

print("Number of tracts:", len(tracts))
print("Original CRS:", tracts.crs)


# Match tract CRS to raster CRS
import rasterio

with rasterio.open(CANOPY_FILE) as src:
    raster_crs = src.crs

print("Canopy raster CRS:", raster_crs)

tracts = tracts.to_crs(raster_crs)


print()
print("Calculating mean tree canopy for each tract...")
print("This may take a few minutes.")


stats = zonal_stats(
    tracts,
    CANOPY_FILE,
    stats=["mean", "count"],
    nodata=255,
)


tracts["canopy_pct"] = [
    item["mean"] for item in stats
]

tracts["canopy_pixels"] = [
    item["count"] for item in stats
]


# Keep the tract identifier as text
tracts["GEOID"] = tracts["GEOID"].astype(str)


output = pd.DataFrame({
    "GEOID": tracts["GEOID"],
    "NAME": tracts["NAME"],
    "canopy_pct": tracts["canopy_pct"],
    "canopy_pixels": tracts["canopy_pixels"],
})


output["canopy_pct"] = output["canopy_pct"].round(2)

output.to_csv(
    OUTPUT_FILE,
    index=False,
)


print()
print("SUCCESS")
print("Saved:")
print(OUTPUT_FILE)

print()
print("First 10 rows:")
print(output.head(10))

print()
print("Tracts:", len(output))
print(
    "Missing canopy:",
    output["canopy_pct"].isna().sum()
)

print(
    "Average tract canopy:",
    round(output["canopy_pct"].mean(), 2),
    "%"
)