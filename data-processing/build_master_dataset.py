from pathlib import Path

import geopandas as gpd
import pandas as pd


BASE_DIR = Path(__file__).resolve().parent
RAW_DIR = BASE_DIR / "raw"
PROCESSED_DIR = BASE_DIR / "processed"

TRACT_FILE = RAW_DIR / "tl_2022_04_tract.shp"
CANOPY_SVI_FILE = PROCESSED_DIR / "canopy_svi_by_tract.csv"
HEAT_FILE = PROCESSED_DIR / "heat_by_tract.csv"

OUTPUT_GEOJSON = PROCESSED_DIR / "arizona_shadesignal_master.geojson"
OUTPUT_CSV = PROCESSED_DIR / "arizona_shadesignal_master.csv"


# --------------------------------------------------
# READ DATA
# --------------------------------------------------

print("Reading Arizona tract geometry...")

tracts = gpd.read_file(TRACT_FILE)

tracts["GEOID"] = (
    tracts["GEOID"]
    .astype(str)
    .str.zfill(11)
)


print("Reading canopy + SVI...")

base = pd.read_csv(
    CANOPY_SVI_FILE,
    dtype={"GEOID": str}
)

base["GEOID"] = base["GEOID"].str.zfill(11)


print("Reading NASA heat data...")

heat = pd.read_csv(
    HEAT_FILE,
    dtype={"GEOID": str}
)

heat["GEOID"] = heat["GEOID"].str.zfill(11)


# --------------------------------------------------
# PREPARE INDICATORS
# --------------------------------------------------

heat_small = heat[
    [
        "GEOID",
        "summer_lst_c",
        "summer_lst_median_c",
        "heat_pixels",
    ]
].copy()


indicators = base.merge(
    heat_small,
    on="GEOID",
    how="left"
)


# Rename SVI field to something clearer for website use
indicators = indicators.rename(
    columns={
        "RPL_THEMES": "svi"
    }
)


# --------------------------------------------------
# JOIN TO GEOMETRY
# --------------------------------------------------

master = tracts.merge(
    indicators,
    on="GEOID",
    how="left",
    suffixes=("_tract", "")
)


# --------------------------------------------------
# CLEAN OUTPUT FIELDS
# --------------------------------------------------

# Keep only fields needed by ShadeSignal
master = master[
    [
        "GEOID",
        "COUNTY",
        "LOCATION",
        "canopy_pct",
        "summer_lst_c",
        "summer_lst_median_c",
        "svi",
        "canopy_pixels",
        "heat_pixels",
        "geometry",
    ]
].copy()


# Numeric cleanup
for column in [
    "canopy_pct",
    "summer_lst_c",
    "summer_lst_median_c",
    "svi",
]:
    master[column] = pd.to_numeric(
        master[column],
        errors="coerce"
    )


master["canopy_pct"] = master["canopy_pct"].round(2)
master["summer_lst_c"] = master["summer_lst_c"].round(2)
master["summer_lst_median_c"] = master[
    "summer_lst_median_c"
].round(2)

master["svi"] = master["svi"].round(4)


# --------------------------------------------------
# WEB-FRIENDLY GEOMETRY
# --------------------------------------------------

# MapLibre expects longitude/latitude GeoJSON
master = master.to_crs("EPSG:4326")


# --------------------------------------------------
# VALIDATE
# --------------------------------------------------

print()
print("MASTER DATASET SUMMARY")
print("------------------------------")

print("Total tracts:", len(master))

print(
    "Canopy available:",
    master["canopy_pct"].notna().sum()
)

print(
    "Heat available:",
    master["summer_lst_c"].notna().sum()
)

print(
    "SVI available:",
    master["svi"].notna().sum()
)

print(
    "Missing heat:",
    master["summer_lst_c"].isna().sum()
)

print(
    "Missing SVI:",
    master["svi"].isna().sum()
)


# --------------------------------------------------
# SAVE CSV
# --------------------------------------------------

csv_output = master.drop(
    columns="geometry"
)

csv_output.to_csv(
    OUTPUT_CSV,
    index=False
)


# --------------------------------------------------
# SAVE GEOJSON
# --------------------------------------------------

master.to_file(
    OUTPUT_GEOJSON,
    driver="GeoJSON"
)


print()
print("SUCCESS")
print()
print("Created:")
print(OUTPUT_CSV)
print(OUTPUT_GEOJSON)

print()
print("Sample:")
print(
    master[
        [
            "GEOID",
            "COUNTY",
            "canopy_pct",
            "summer_lst_c",
            "svi",
        ]
    ].head(10)
)