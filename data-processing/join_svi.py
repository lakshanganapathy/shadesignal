from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent

CANOPY_FILE = BASE_DIR / "processed" / "canopy_by_tract.csv"
SVI_FILE = BASE_DIR / "raw" / "ARIZONA.csv"

OUTPUT_FILE = BASE_DIR / "processed" / "canopy_svi_by_tract.csv"

print("Reading canopy data...")
canopy = pd.read_csv(
    CANOPY_FILE,
    dtype={"GEOID": str}
)

print("Reading CDC SVI data...")
svi = pd.read_csv(
    SVI_FILE,
    dtype={"FIPS": str}
)

# Preserve leading zeros
canopy["GEOID"] = canopy["GEOID"].str.zfill(11)
svi["FIPS"] = svi["FIPS"].str.zfill(11)

print("Canopy tracts:", len(canopy))
print("SVI tracts:", len(svi))

# Keep only fields needed for the MVP
svi_small = svi[
    [
        "FIPS",
        "COUNTY",
        "LOCATION",
        "RPL_THEMES",
    ]
].copy()

# Join canopy and SVI
merged = canopy.merge(
    svi_small,
    left_on="GEOID",
    right_on="FIPS",
    how="left",
)

merged = merged.drop(columns=["FIPS"])


# --------------------------------------------------
# CLEAN INVALID CDC SVI VALUES
# --------------------------------------------------

# CDC negative values such as -999 mean unavailable data.
# Valid RPL_THEMES values are between 0 and 1.
merged.loc[
    (merged["RPL_THEMES"] < 0) |
    (merged["RPL_THEMES"] > 1),
    "RPL_THEMES"
] = pd.NA


# --------------------------------------------------
# SAVE CLEAN DATA
# --------------------------------------------------

merged.to_csv(
    OUTPUT_FILE,
    index=False,
)

print()
print("SUCCESS")
print("Saved:")
print(OUTPUT_FILE)

print()
print("Valid SVI:", merged["RPL_THEMES"].notna().sum())
print("Unavailable SVI:", merged["RPL_THEMES"].isna().sum())

print()
print("Sample:")
print(
    merged[
        [
            "GEOID",
            "COUNTY",
            "canopy_pct",
            "RPL_THEMES",
        ]
    ].head(10)
)