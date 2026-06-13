import pandas as pd
import requests
from tqdm import tqdm
import time

# =========================
# LOAD COORDINATES
# =========================

coords = pd.read_csv(
    "data/raw/climate/country_coordinates.csv"
)

# =========================
# CLEAN COUNTRY NAMES
# =========================

coords['Country'] = coords['Country'].replace({

    'China, mainland': 'China',
    'China, Hong Kong SAR': 'Hong Kong',
    'China, Taiwan Province of': 'Taiwan',
    'Bolivia (Plurinational State of)': 'Bolivia',
    'Iran (Islamic Republic of)': 'Iran'

})

# =========================
# PARAMETERS
# =========================

parameters = [
    "T2M",
    "PRECTOTCORR",
    "RH2M",
    "WS2M",
    "ALLSKY_SFC_SW_DWN"
]

# =========================
# STORAGE
# =========================

all_data = []

# =========================
# REQUEST HEADERS
# =========================

headers = {
    "User-Agent": "Mozilla/5.0"
}

# =========================
# LOOP COUNTRIES
# =========================

for index, row in tqdm(coords.iterrows(), total=len(coords)):

    country = row['Country']
    lat = row['Latitude']
    lon = row['Longitude']

    url = (
        "https://power.larc.nasa.gov/api/temporal/climatology/point?"
        f"parameters={','.join(parameters)}"
        f"&community=RE"
        f"&latitude={lat}"
        f"&longitude={lon}"
        "&format=JSON"
    )

    try:

        response = requests.get(
            url,
            headers=headers,
            timeout=60
        )

        print(f"\n{country} -> Status: {response.status_code}")

        if response.status_code != 200:
            print(f"FAILED: {country}")
            continue

        data = response.json()

        if 'properties' not in data:
            print(f"No data for {country}")
            continue

        climate = data['properties']['parameter']

        # Create yearly approximation
        for year in range(2000, 2026):

            all_data.append({

                'Country': country,
                'Year': year,

                'Temperature':
                    climate['T2M'].get('ANN', None),

                'Rainfall':
                    climate['PRECTOTCORR'].get('ANN', None),

                'Humidity':
                    climate['RH2M'].get('ANN', None),

                'WindSpeed':
                    climate['WS2M'].get('ANN', None),

                'SolarRadiation':
                    climate['ALLSKY_SFC_SW_DWN'].get('ANN', None)

            })

        print(f"SUCCESS: {country}")

        time.sleep(1)

    except Exception as e:

        print(f"ERROR: {country}")
        print(e)

# =========================
# DATAFRAME
# =========================

climate_df = pd.DataFrame(all_data)

# Remove duplicates
climate_df = climate_df.drop_duplicates()

# =========================
# SAVE
# =========================

output_file = (
    "data/raw/climate/global_climate_data.csv"
)

climate_df.to_csv(
    output_file,
    index=False
)

# =========================
# FINAL OUTPUT
# =========================

print("\n===================")
print("EXTRACTION COMPLETE")
print("===================")

print("\nDataset Shape:")
print(climate_df.shape)

print("\nSaved File:")
print(output_file)

print("\nPreview:")
print(climate_df.head())