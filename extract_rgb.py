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

os.makedirs("satellite/rgb", exist_ok=True)

# =========================
# LOAD COUNTRY COORDINATES
# =========================

coords = pd.read_csv(
    "data/raw/climate/country_coordinates.csv"
)

# =========================
# LOOP THROUGH COUNTRIES
# =========================

for index, row in coords.iterrows():

    country = row['Country']
    lat = row['Latitude']
    lon = row['Longitude']

    try:

        print(f"\nProcessing: {country}")

        # Create point geometry
        point = ee.Geometry.Point([lon, lat])

        # Sentinel-2 image collection
        rgb_collection = (
            ee.ImageCollection("COPERNICUS/S2_SR_HARMONIZED")
            .filterDate('2020-01-01', '2020-12-31')
            .filterBounds(point)
            .filter(ee.Filter.lt('CLOUDY_PIXEL_PERCENTAGE', 20))
            .median()
        )

        # Select RGB bands
        rgb_image = rgb_collection.select(['B4', 'B3', 'B2'])

        # Output path
        output_path = (
            f"satellite/rgb/{country}_rgb.tif"
        )

        # Skip existing files
        if os.path.exists(output_path):

            print(f"Already exists: {country}")
            continue

        # Export RGB image
        geemap.ee_export_image(

            rgb_image,

            filename=output_path,

            scale=100,

            region=point.buffer(50000).bounds(),

            file_per_band=False

        )

        print(f"Saved: {output_path}")

    except Exception as e:

        print(f"FAILED: {country}")
        print(e)

print("\nRGB extraction completed!")