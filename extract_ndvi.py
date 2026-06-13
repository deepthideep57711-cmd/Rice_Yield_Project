import ee
import geemap
import pandas as pd
import os

# =========================
# INITIALIZE EARTH ENGINE
# =========================

ee.Initialize(project='natural-chiller-496617-f5')

# =========================
# CREATE OUTPUT FOLDER
# =========================

os.makedirs("satellite/ndvi", exist_ok=True)

# =========================
# LOAD COUNTRY COORDINATES
# =========================

coords = pd.read_csv(
    "data/raw/climate/country_coordinates.csv"
)

# =========================
# SELECT FIRST 5 COUNTRIES
# (for testing)
# =========================

# =========================
# LOOP THROUGH COUNTRIES
# =========================

for index, row in coords.iterrows():

    country = row['Country']
    lat = row['Latitude']
    lon = row['Longitude']

    try:

        print(f"\nProcessing: {country}")

        # Point geometry
        point = ee.Geometry.Point([lon, lat])

        # MODIS NDVI collection
        ndvi_collection = (
            ee.ImageCollection("MODIS/061/MOD13A2")
            .filterDate('2020-01-01', '2020-12-31')
            .select('NDVI')
        )

        # Mean NDVI image
        ndvi_image = ndvi_collection.mean()

        # Output path
        output_path = (
            f"satellite/ndvi/{country}_ndvi.tif"
        )

        # Skip existing files
        if os.path.exists(output_path):

            print(f"Already exists: {country}")
            continue

        # Export image
        geemap.ee_export_image(

            ndvi_image,

            filename=output_path,

            scale=1000,

            region=point.buffer(50000).bounds(),

            file_per_band=False

        )

        print(f"Saved: {output_path}")

    except Exception as e:

        print(f"FAILED: {country}")
        print(e)

print("\nNDVI extraction completed!")