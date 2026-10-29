from pathlib import Path
import rasterio
import numpy as np

BASE_DIR = Path(__file__).resolve().parent
RASTER = BASE_DIR / "raw" / "arizona_tree_canopy_2022.tif"

with rasterio.open(RASTER) as src:
    data = src.read(1)

    print("CRS:", src.crs)
    print("Width:", src.width)
    print("Height:", src.height)
    print("Bands:", src.count)
    print("Data type:", src.dtypes[0])
    print("NoData:", src.nodata)
    print("Bounds:", src.bounds)

    valid = data[
        (data >= 0) &
        (data <= 100)
    ]

    print()
    print("Valid canopy pixels:", valid.size)

    if valid.size > 0:
        print("Minimum canopy:", valid.min(), "%")
        print("Maximum canopy:", valid.max(), "%")
        print("Mean canopy:", round(float(valid.mean()), 2), "%")
        print("Median canopy:", round(float(np.median(valid)), 2), "%")