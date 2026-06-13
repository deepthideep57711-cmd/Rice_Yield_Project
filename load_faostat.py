import pandas as pd

# Load dataset
df = pd.read_csv("data/raw/faostat/rice_production.csv")

# Show first 5 rows
print(df.head())

# Show columns
print(df.columns)

# Dataset shape
print(df.shape)