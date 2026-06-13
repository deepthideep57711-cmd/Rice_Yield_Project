import pandas as pd
from geopy.geocoders import Nominatim
from tqdm import tqdm
import time

# Load rice dataset
df = pd.read_csv("data/raw/faostat/ml_ready_rice.csv")

# Get unique countries
countries = df['Country'].unique()

# Initialize geocoder
geolocator = Nominatim(user_agent="rice_climate_project")

# Store coordinates
country_data = []

# Loop through countries
for country in tqdm(countries):

    try:
        location = geolocator.geocode(country)

        if location:
            country_data.append({
                'Country': country,
                'Latitude': location.latitude,
                'Longitude': location.longitude
            })

        time.sleep(1)

    except:
        print(f"Error for {country}")

# Create dataframe
coord_df = pd.DataFrame(country_data)

# Save
coord_df.to_csv(
    "data/raw/climate/country_coordinates.csv",
    index=False
)

print("\nCoordinates extraction complete!")
print(coord_df.head())