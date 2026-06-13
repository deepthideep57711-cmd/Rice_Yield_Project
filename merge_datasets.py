import pandas as pd

# =========================
# LOAD DATASETS
# =========================

rice_df = pd.read_csv(
    "data/raw/faostat/ml_ready_rice.csv"
)

climate_df = pd.read_csv(
    "data/raw/climate/global_climate_data.csv"
)

# =========================
# CHECK DATA
# =========================

print("\nRice Dataset Shape:")
print(rice_df.shape)

print("\nClimate Dataset Shape:")
print(climate_df.shape)

# =========================
# CLEAN COUNTRY NAMES
# =========================

rice_df['Country'] = rice_df['Country'].str.strip()
climate_df['Country'] = climate_df['Country'].str.strip()

# =========================
# MERGE DATASETS
# =========================

master_df = pd.merge(

    rice_df,
    climate_df,

    on=['Country', 'Year'],

    how='inner'

)

# =========================
# REMOVE DUPLICATES
# =========================

master_df = master_df.drop_duplicates()

# =========================
# CHECK MISSING VALUES
# =========================

print("\nMissing Values:")
print(master_df.isnull().sum())

# =========================
# FINAL SHAPE
# =========================

print("\nMerged Dataset Shape:")
print(master_df.shape)

# =========================
# SAVE DATASET
# =========================

output_path = (
    "data/master_dataset.csv"
)

master_df.to_csv(
    output_path,
    index=False
)

# =========================
# PREVIEW
# =========================

print("\nFirst Rows:")
print(master_df.head())

print("\nDataset saved successfully!")
print(f"Location: {output_path}")