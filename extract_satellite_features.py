import rasterio
import numpy as np
import pandas as pd
import os

# =========================
# NDVI FOLDER
# =========================

ndvi_folder = "satellite/ndvi"

# =========================
# EVI FOLDER
# =========================

evi_folder = "satellite/evi"

# =========================
# STORAGE
# =========================

satellite_features = []

# =========================
# GET COUNTRY FILES
# =========================

ndvi_files = os.listdir(ndvi_folder)

# =========================
# LOOP THROUGH FILES
# =========================

for file in ndvi_files:

    try:

        # Skip non-tif
        if not file.endswith(".tif"):
            continue

        # Country name
        country = file.replace("_ndvi.tif", "")

        print(f"\nProcessing: {country}")

        # -------------------------
        # NDVI PROCESSING
        # -------------------------

        ndvi_path = os.path.join(
            ndvi_folder,
            file
        )

        with rasterio.open(ndvi_path) as src:

            ndvi = src.read(1)

            ndvi = ndvi.astype(float)

            ndvi_mean = np.nanmean(ndvi)
            ndvi_std = np.nanstd(ndvi)

        # -------------------------
        # EVI PROCESSING
        # -------------------------

        evi_path = os.path.join(
            evi_folder,
            f"{country}_evi.tif"
        )

        with rasterio.open(evi_path) as src:

            evi = src.read(1)

            evi = evi.astype(float)

            evi_mean = np.nanmean(evi)
            evi_std = np.nanstd(evi)

        # -------------------------
        # STORE FEATURES
        # -------------------------

        satellite_features.append({

            'Country': country,

            'NDVI_Mean': ndvi_mean,
            'NDVI_STD': ndvi_std,

            'EVI_Mean': evi_mean,
            'EVI_STD': evi_std

        })

        print(f"Finished: {country}")

    except Exception as e:

        print(f"FAILED: {country}")
        print(e)

# =========================
# CREATE DATAFRAME
# =========================

satellite_df = pd.DataFrame(
    satellite_features
)

# =========================
# SAVE CSV
# =========================

output_path = (
    "data/processed/satellite_features.csv"
)

satellite_df.to_csv(
    output_path,
    index=False
)

# =========================
# FINAL OUTPUT
# =========================

print("\n====================")
print("EXTRACTION COMPLETED")
print("====================")

print("\nDataset Shape:")
print(satellite_df.shape)

print("\nPreview:")
print(satellite_df.head())

print(f"\nSaved: {output_path}")