from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent

HEAT_FILE = BASE_DIR / "processed" / "heat_by_tract.csv"
SVI_FILE = BASE_DIR / "processed" / "canopy_svi_by_tract.csv"

heat = pd.read_csv(HEAT_FILE, dtype={"GEOID": str})
base = pd.read_csv(SVI_FILE, dtype={"GEOID": str})

heat["GEOID"] = heat["GEOID"].str.zfill(11)
base["GEOID"] = base["GEOID"].str.zfill(11)

df = base.merge(
    heat[["GEOID", "summer_lst_c"]],
    on="GEOID",
    how="left"
)

print("\nCOUNTY SUMMARY")
print("------------------------------")

summary = (
    df.groupby("COUNTY")
    .agg(
        tracts=("GEOID", "count"),
        canopy_pct=("canopy_pct", "mean"),
        summer_lst_c=("summer_lst_c", "mean"),
        svi=("RPL_THEMES", "mean"),
    )
    .round(2)
)

for county in [
    "Maricopa County",
    "Pima County",
    "Coconino County",
    "Yuma County",
]:
    if county in summary.index:
        print("\n", county)
        print(summary.loc[county])

print("\n\nHOTTEST COUNTIES")
print(
    summary.sort_values(
        "summer_lst_c",
        ascending=False
    )[["summer_lst_c", "canopy_pct"]].head(10)
)

print("\n\nCOOLEST COUNTIES")
print(
    summary.sort_values(
        "summer_lst_c"
    )[["summer_lst_c", "canopy_pct"]].head(10)
)