from pathlib import Path
import requests
import geopandas as gpd

# --------------------------------------------------
# PATHS
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent
RAW_DIR = BASE_DIR / "raw"

TRACT_FILE = RAW_DIR / "tl_2022_04_tract.shp"
OUTPUT_FILE = RAW_DIR / "arizona_tree_canopy_2022.tif"

# Official USDA Forest Service NLCD Tree Canopy Cover ImageServer
SERVICE_URL = (
    "https://imagery.geoplatform.gov/iipp/rest/services/"
    "Vegetation/USFS_EDW_NLCD_TCC_CONUS/ImageServer/exportImage"
)

print("Reading Arizona census tracts...")

tracts = gpd.read_file(TRACT_FILE)

# Convert boundary to latitude/longitude for requesting Arizona extent
tracts_wgs84 = tracts.to_crs("EPSG:4326")

minx, miny, maxx, maxy = tracts_wgs84.total_bounds

print("Arizona extent:")
print(f"West : {minx}")
print(f"South: {miny}")
print(f"East : {maxx}")
print(f"North: {maxy}")

# --------------------------------------------------
# REQUEST USDA CANOPY DATA
# --------------------------------------------------

params = {
    "bbox": f"{minx},{miny},{maxx},{maxy}",
    "bboxSR": "4326",
    "imageSR": "4326",

    # Request a manageable Arizona raster.
    # We will aggregate canopy to census tracts later.
    "size": "4000,4500",

    "format": "tiff",
    "pixelType": "U8",

    # Request 2022 imagery from the time-enabled service
    "time": "1640995200000,1672531199000",

    "f": "image",
}

print()
print("Requesting 2022 USDA tree-canopy raster...")
print("This may take a little time.")

response = requests.get(
    SERVICE_URL,
    params=params,
    timeout=180,
)

response.raise_for_status()

content_type = response.headers.get("content-type", "")

print("Response type:", content_type)

if "image" not in content_type.lower() and "tiff" not in content_type.lower():
    print(response.text[:1000])
    raise RuntimeError(
        "USDA service did not return a raster image."
    )

OUTPUT_FILE.write_bytes(response.content)

print()
print("SUCCESS")
print("Saved:")
print(OUTPUT_FILE)
print()
print(
    f"File size: {OUTPUT_FILE.stat().st_size / (1024 * 1024):.2f} MB"
)