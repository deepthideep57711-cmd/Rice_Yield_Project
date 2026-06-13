import pandas as pd

# =========================
# LOAD DATASETS
# =========================

master_df = pd.read_csv(
    "data/processed/cleaned_master_dataset.csv"
)

satellite_df = pd.read_csv(
    "data/processed/satellite_features.csv"
)

# =========================
# CLEAN COUNTRY NAMES
# =========================

master_df['Country'] = (
    master_df['Country']
    .str.strip()
)

satellite_df['Country'] = (
    satellite_df['Country']
    .str.strip()
)

# =========================
# MERGE DATASETS
# =========================

final_df = pd.merge(

    master_df,
    satellite_df,

    on='Country',

    how='left'

)

# =========================
# REMOVE DUPLICATES
# =========================

final_df = final_df.drop_duplicates()

# =========================
# CHECK MISSING VALUES
# =========================

print("\nMissing Values:")
print(final_df.isnull().sum())

# =========================
# FINAL SHAPE
# =========================

print("\nFinal Dataset Shape:")
print(final_df.shape)

# =========================
# SAVE FINAL DATASET
# =========================

output_path = (
    "data/final_spatiotemporal_dataset.csv"
)

final_df.to_csv(
    output_path,
    index=False
)

# =========================
# PREVIEW
# =========================

print("\nFirst Rows:")
print(final_df.head())

print("\nDataset saved successfully!")

print(f"\nLocation: {output_path}")