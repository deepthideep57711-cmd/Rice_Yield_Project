import pandas as pd

# Load cleaned dataset
df = pd.read_csv("data/raw/faostat/cleaned_rice.csv")

# Pivot the table
pivot_df = df.pivot_table(
    index=['Area', 'Year'],
    columns='Element',
    values='Value'
).reset_index()

# Rename columns
pivot_df.columns.name = None

pivot_df = pivot_df.rename(columns={
    'Area': 'Country',
    'Area harvested': 'Area_Harvested',
    'Production': 'Production',
    'Yield': 'Yield'
})

# Save ML-ready dataset
pivot_df.to_csv(
    "data/raw/faostat/ml_ready_rice.csv",
    index=False
)

# Display output
print(pivot_df.head())

# Show shape
print("\nDataset Shape:")
print(pivot_df.shape)