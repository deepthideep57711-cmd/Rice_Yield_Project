import pandas as pd
from sklearn.preprocessing import MinMaxScaler
import os

# =========================
# CREATE OUTPUT FOLDER
# =========================

os.makedirs("data/processed", exist_ok=True)

# =========================
# LOAD DATASET
# =========================

df = pd.read_csv("data/master_dataset.csv")

print("\nOriginal Shape:")
print(df.shape)

# =========================
# HANDLE MISSING VALUES
# =========================

# Fill missing Yield values with median
df['Yield'] = df['Yield'].fillna(
    df['Yield'].median()
)

print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

# =========================
# REMOVE DUPLICATES
# =========================

df = df.drop_duplicates()

# =========================
# OUTLIER REMOVAL
# =========================

numeric_columns = [

    'Area_Harvested',
    'Production',
    'Yield',
    'Temperature',
    'Rainfall',
    'Humidity',
    'WindSpeed',
    'SolarRadiation'

]

for column in numeric_columns:

    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)

    IQR = Q3 - Q1

    lower = Q1 - 1.5 * IQR
    upper = Q3 + 1.5 * IQR

    df = df[
        (df[column] >= lower) &
        (df[column] <= upper)
    ]

print("\nShape After Outlier Removal:")
print(df.shape)

# =========================
# FEATURE ENGINEERING
# =========================

# Yield per harvested area
df['Production_Per_Area'] = (
    df['Production'] / df['Area_Harvested']
)

# Lag feature
df['Previous_Year_Yield'] = (
    df.groupby('Country')['Yield']
    .shift(1)
)

# Rolling average
df['Yield_Rolling_Mean'] = (
    df.groupby('Country')['Yield']
    .rolling(window=3)
    .mean()
    .reset_index(0, drop=True)
)

# Fill new missing values
df = df.fillna(method='bfill')

# =========================
# NORMALIZATION
# =========================

scaler = MinMaxScaler()

scale_columns = [

    'Area_Harvested',
    'Production',
    'Yield',
    'Temperature',
    'Rainfall',
    'Humidity',
    'WindSpeed',
    'SolarRadiation',
    'Production_Per_Area',
    'Previous_Year_Yield',
    'Yield_Rolling_Mean'

]

df[scale_columns] = scaler.fit_transform(
    df[scale_columns]
)

# =========================
# SAVE CLEAN DATASET
# =========================

output_path = (
    "data/processed/cleaned_master_dataset.csv"
)

df.to_csv(
    output_path,
    index=False
)

# =========================
# FINAL OUTPUT
# =========================

print("\nFINAL DATASET SHAPE:")
print(df.shape)

print("\nFirst Rows:")
print(df.head())

print("\nDataset saved successfully!")

print(f"\nLocation: {output_path}")