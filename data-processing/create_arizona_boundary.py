from pathlib import Path
import geopandas as gpd

BASE_DIR = Path(__file__).resolve().parent

TRACT_FILE = BASE_DIR / "raw" / "tl_2022_04_tract.shp"
OUTPUT_FILE = BASE_DIR / "processed" / "arizona_boundary.geojson"

print("Reading Arizona census tracts...")

tracts = gpd.read_file(TRACT_FILE)

# Dissolve all census tracts into one Arizona polygon
arizona = tracts.dissolve()

# AppEEARS works well with WGS84 GeoJSON
arizona = arizona.to_crs("EPSG:4326")

arizona.to_file(
    OUTPUT_FILE,
    driver="GeoJSON"
)

print("SUCCESS")
print("Created:")
print(OUTPUT_FILE)