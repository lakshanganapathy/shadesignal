from pathlib import Path
import re

import geopandas as gpd
import numpy as np
import pandas as pd
import rasterio
from rasterio.warp import reproject, Resampling
from rasterstats import zonal_stats


BASE_DIR = Path(__file__).resolve().parent

NASA_DIR = BASE_DIR / "raw" / "nasa_lst_2023"
TRACT_FILE = BASE_DIR / "raw" / "tl_2022_04_tract.shp"

PROCESSED_DIR = BASE_DIR / "processed"
PROCESSED_DIR.mkdir(exist_ok=True)

MEDIAN_RASTER = PROCESSED_DIR / "arizona_summer_lst_2023.tif"
OUTPUT_CSV = PROCESSED_DIR / "heat_by_tract.csv"


# --------------------------------------------------
# FIND NASA FILES
# --------------------------------------------------

lst_files = sorted(NASA_DIR.glob("*LST_Day_1km*.tif"))
qc_files = sorted(NASA_DIR.glob("*QC_Day*.tif"))

print("LST files found:", len(lst_files))
print("QC files found :", len(qc_files))

if len(lst_files) == 0:
    raise RuntimeError("No LST files found.")

if len(lst_files) != len(qc_files):
    raise RuntimeError(
        "Number of LST and QC files does not match."
    )


# --------------------------------------------------
# MATCH FILES BY MODIS DAY
# --------------------------------------------------

def extract_day(path):
    match = re.search(r"doy(\d+)", path.name)

    if not match:
        raise RuntimeError(
            f"Could not find MODIS day in filename: {path.name}"
        )

    return match.group(1)


lst_by_day = {
    extract_day(path): path
    for path in lst_files
}

qc_by_day = {
    extract_day(path): path
    for path in qc_files
}

common_days = sorted(
    set(lst_by_day) & set(qc_by_day)
)

print("Matched observation dates:", len(common_days))

if len(common_days) == 0:
    raise RuntimeError(
        "No matching LST/QC observation dates found."
    )


# --------------------------------------------------
# PROCESS EACH NASA OBSERVATION
# --------------------------------------------------

temperature_stack = []

reference_profile = None
reference_shape = None


for day in common_days:

    lst_path = lst_by_day[day]
    qc_path = qc_by_day[day]

    print("Processing:", day)

    with rasterio.open(lst_path) as lst_src:

        lst_raw = lst_src.read(1)

        if reference_profile is None:
            reference_profile = lst_src.profile.copy()
            reference_shape = lst_raw.shape

        # MOD11A2 LST scale factor = 0.02 Kelvin
        lst_kelvin = lst_raw.astype("float32") * 0.02

        # Kelvin -> Celsius
        lst_celsius = lst_kelvin - 273.15


    with rasterio.open(qc_path) as qc_src:

        qc = qc_src.read(1)

        # QC_Day bits 0-1:
        #
        # 00 = LST produced, good quality
        # 01 = LST produced, other quality
        # 10 = not produced due to cloud
        # 11 = not produced for other reason
        #
        # Keep 00 and 01.
        mandatory_qa = qc & 0b11

        good_quality = (
            (mandatory_qa == 0) |
            (mandatory_qa == 1)
        )


    # Physically reasonable daytime surface-temperature range.
    # This also removes fill/invalid values after scaling.
    valid_temperature = (
        (lst_celsius > -20) &
        (lst_celsius < 80)
    )

    valid = good_quality & valid_temperature

    cleaned = np.where(
        valid,
        lst_celsius,
        np.nan
    ).astype("float32")

    temperature_stack.append(cleaned)


# --------------------------------------------------
# SUMMER MEDIAN
# --------------------------------------------------

stack = np.stack(
    temperature_stack,
    axis=0
)

print()
print("Calculating summer median LST...")

with np.errstate(all="ignore"):
    summer_median = np.nanmedian(
        stack,
        axis=0
    ).astype("float32")


valid_pixels = summer_median[
    np.isfinite(summer_median)
]

print(
    "Valid summer pixels:",
    valid_pixels.size
)

if valid_pixels.size > 0:

    print(
        "Summer LST minimum:",
        round(float(valid_pixels.min()), 2),
        "C"
    )

    print(
        "Summer LST maximum:",
        round(float(valid_pixels.max()), 2),
        "C"
    )

    print(
        "Summer LST mean:",
        round(float(valid_pixels.mean()), 2),
        "C"
    )


# --------------------------------------------------
# SAVE SUMMER MEDIAN RASTER
# --------------------------------------------------

reference_profile.update(
    dtype="float32",
    count=1,
    nodata=-9999.0,
    compress="lzw"
)

output_raster = np.where(
    np.isfinite(summer_median),
    summer_median,
    -9999.0
).astype("float32")


with rasterio.open(
    MEDIAN_RASTER,
    "w",
    **reference_profile
) as dst:

    dst.write(
        output_raster,
        1
    )


print()
print("Saved summer LST raster:")
print(MEDIAN_RASTER)


# --------------------------------------------------
# AGGREGATE HEAT TO CENSUS TRACTS
# --------------------------------------------------

print()
print("Reading Arizona census tracts...")

tracts = gpd.read_file(
    TRACT_FILE
)

with rasterio.open(
    MEDIAN_RASTER
) as src:

    tracts = tracts.to_crs(
        src.crs
    )


print(
    "Calculating tract-level summer LST..."
)

stats = zonal_stats(
    tracts,
    MEDIAN_RASTER,
    stats=[
        "mean",
        "median",
        "count"
    ],
    nodata=-9999.0
)


tracts["summer_lst_c"] = [
    item["mean"]
    for item in stats
]

tracts["summer_lst_median_c"] = [
    item["median"]
    for item in stats
]

tracts["heat_pixels"] = [
    item["count"]
    for item in stats
]


tracts["GEOID"] = (
    tracts["GEOID"]
    .astype(str)
    .str.zfill(11)
)


output = pd.DataFrame({
    "GEOID":
        tracts["GEOID"],

    "NAME":
        tracts["NAME"],

    "summer_lst_c":
        tracts["summer_lst_c"],

    "summer_lst_median_c":
        tracts["summer_lst_median_c"],

    "heat_pixels":
        tracts["heat_pixels"],
})


output[
    "summer_lst_c"
] = output[
    "summer_lst_c"
].round(2)


output[
    "summer_lst_median_c"
] = output[
    "summer_lst_median_c"
].round(2)


output.to_csv(
    OUTPUT_CSV,
    index=False
)


# --------------------------------------------------
# SUMMARY
# --------------------------------------------------

print()
print("SUCCESS")

print("Saved:")
print(OUTPUT_CSV)

print()

print(
    "Arizona tracts:",
    len(output)
)

print(
    "Tracts with heat data:",
    output["summer_lst_c"]
    .notna()
    .sum()
)

print(
    "Missing heat:",
    output["summer_lst_c"]
    .isna()
    .sum()
)

print(
    "Average tract summer LST:",
    round(
        output["summer_lst_c"].mean(),
        2
    ),
    "C"
)

print()

print("Sample:")

print(
    output[
        [
            "GEOID",
            "summer_lst_c",
            "summer_lst_median_c",
            "heat_pixels",
        ]
    ].head(10)
)