import pandas as pd

# Load data
df = pd.read_csv("data/raw/faostat/rice_production.csv")

# Keep useful columns only
df = df[[
    'Area',
    'Item',
    'Element',
    'Year',
    'Unit',
    'Value'
]]

# Remove missing values
df = df.dropna()

# Save cleaned file
df.to_csv("data/raw/faostat/cleaned_rice.csv", index=False)

print("Dataset cleaned successfully!")
print(df.head())