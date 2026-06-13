import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# =========================
# CREATE OUTPUT FOLDER
# =========================

os.makedirs("outputs/plots", exist_ok=True)

# =========================
# LOAD DATASET
# =========================

df = pd.read_csv("data/master_dataset.csv")

# =========================
# BASIC INFORMATION
# =========================

print("\n======================")
print("DATASET INFORMATION")
print("======================")

print(df.info())

print("\n======================")
print("FIRST ROWS")
print("======================")

print(df.head())

print("\n======================")
print("DATASET SHAPE")
print("======================")

print(df.shape)

# =========================
# MISSING VALUES
# =========================

print("\n======================")
print("MISSING VALUES")
print("======================")

print(df.isnull().sum())

# =========================
# DESCRIPTIVE STATISTICS
# =========================

print("\n======================")
print("STATISTICS")
print("======================")

print(df.describe())

# =========================
# HISTOGRAMS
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

    plt.figure(figsize=(8,5))

    sns.histplot(df[column], kde=True)

    plt.title(f"{column} Distribution")

    plt.tight_layout()

    plt.savefig(
        f"outputs/plots/{column}_histogram.png"
    )

    plt.close()

# =========================
# CORRELATION HEATMAP
# =========================

plt.figure(figsize=(10,8))

correlation = df[numeric_columns].corr()

sns.heatmap(
    correlation,
    annot=True,
    cmap='coolwarm'
)

plt.title("Feature Correlation Heatmap")

plt.tight_layout()

plt.savefig(
    "outputs/plots/correlation_heatmap.png"
)

plt.close()

# =========================
# YIELD TREND OVER YEARS
# =========================

yearly_yield = df.groupby('Year')['Yield'].mean()

plt.figure(figsize=(10,6))

plt.plot(
    yearly_yield.index,
    yearly_yield.values,
    marker='o'
)

plt.title("Average Rice Yield Over Years")

plt.xlabel("Year")

plt.ylabel("Yield")

plt.grid(True)

plt.tight_layout()

plt.savefig(
    "outputs/plots/yield_trend.png"
)

plt.close()

# =========================
# TOP 10 COUNTRIES
# =========================

top_countries = (

    df.groupby('Country')['Production']
    .mean()
    .sort_values(ascending=False)
    .head(10)

)

plt.figure(figsize=(12,6))

sns.barplot(
    x=top_countries.index,
    y=top_countries.values
)

plt.xticks(rotation=45)

plt.title("Top 10 Rice Producing Countries")

plt.ylabel("Average Production")

plt.tight_layout()

plt.savefig(
    "outputs/plots/top_countries.png"
)

plt.close()

# =========================
# OUTLIER DETECTION
# =========================

for column in numeric_columns:

    plt.figure(figsize=(8,4))

    sns.boxplot(x=df[column])

    plt.title(f"{column} Outliers")

    plt.tight_layout()

    plt.savefig(
        f"outputs/plots/{column}_boxplot.png"
    )

    plt.close()

# =========================
# FINISHED
# =========================

print("\n======================")
print("EDA COMPLETED")
print("======================")

print("\nPlots saved in:")
print("outputs/plots/")