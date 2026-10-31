"""Build ShadeSignal GeoJSON with priority-scoring results."""

from pathlib import Path

import geopandas as gpd
import pandas as pd


# ---------------------------------------------------------
# Paths
# ---------------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent
PROCESSED_DIR = BASE_DIR / "processed"

MASTER_GEOJSON = (
    PROCESSED_DIR / "arizona_shadesignal_master.geojson"
)

PRIORITY_CSV = (
    PROCESSED_DIR / "arizona_shadesignal_priority.csv"
)

OUTPUT_GEOJSON = (
    PROCESSED_DIR / "arizona_shadesignal_priority.geojson"
)


# ---------------------------------------------------------
# Load files
# ---------------------------------------------------------

print("Loading master GeoJSON...")

geo = gpd.read_file(MASTER_GEOJSON)

print(f"GeoJSON features: {len(geo)}")


print("Loading priority CSV...")

priority = pd.read_csv(
    PRIORITY_CSV,
    dtype={"GEOID": str},
)

print(f"Priority records: {len(priority)}")


# ---------------------------------------------------------
# Preserve GEOID formatting
# ---------------------------------------------------------

geo["GEOID"] = (
    geo["GEOID"]
    .astype(str)
    .str.zfill(11)
)

priority["GEOID"] = (
    priority["GEOID"]
    .astype(str)
    .str.zfill(11)
)


# ---------------------------------------------------------
# Select only NEW priority fields
#
# The master GeoJSON already contains heat, canopy,
# vulnerability, county, location, etc.
# ---------------------------------------------------------

priority_columns = [
    "GEOID",
    "heat_priority",
    "canopy_deficit",
    "vulnerability_priority",
    "priority_score",
    "priority_rank",
    "heat_contribution",
    "canopy_contribution",
    "vulnerability_contribution",
]

priority_subset = priority[priority_columns].copy()


# ---------------------------------------------------------
# Validate GEOIDs before joining
# ---------------------------------------------------------

if geo["GEOID"].duplicated().any():
    raise ValueError(
        "Duplicate GEOIDs found in master GeoJSON."
    )

if priority_subset["GEOID"].duplicated().any():
    raise ValueError(
        "Duplicate GEOIDs found in priority CSV."
    )


# ---------------------------------------------------------
# Join priority results to tract geometry
# ---------------------------------------------------------

result = geo.merge(
    priority_subset,
    on="GEOID",
    how="left",
    validate="one_to_one",
)

print(f"Joined features: {len(result)}")


# ---------------------------------------------------------
# Basic validation
# ---------------------------------------------------------

if len(result) != len(geo):
    raise ValueError(
        "Feature count changed during priority join."
    )

scored_count = result[
    "priority_score"
].notna().sum()

unscored_count = result[
    "priority_score"
].isna().sum()

print(f"Scored GeoJSON features: {scored_count}")
print(f"Unscored GeoJSON features: {unscored_count}")


# ---------------------------------------------------------
# Preserve geographic coordinates
# ---------------------------------------------------------

if result.crs is None:
    raise ValueError(
        "GeoJSON has no coordinate reference system."
    )

result = result.to_crs("EPSG:4326")


# ---------------------------------------------------------
# Save
# ---------------------------------------------------------

result.to_file(
    OUTPUT_GEOJSON,
    driver="GeoJSON",
)

print()
print("SUCCESS")
print("-------")
print(f"Created: {OUTPUT_GEOJSON}")

print()
print(
    "Priority fields added to Arizona tract geometry:"
)

for column in priority_columns[1:]:
    print(f"  {column}")

print()
print(
    "The original master GeoJSON was not modified."
)