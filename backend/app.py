from flask import Flask, request, jsonify
import joblib
import numpy as np
import os


from pymongo import MongoClient
from datetime import datetime

# =========================
# INITIALIZE FLASK
# =========================

app = Flask(__name__)

# =========================
# LOAD MODEL
# =========================

model = joblib.load(
    "models/rice_yield_model.pkl"
)

print("Model loaded successfully!")

# =========================
# CONNECT MONGODB
# =========================
MONGO_URI = os.environ.get("MONGO_URI")

client = MongoClient(MONGO_URI)

db = client["rice_yield_db"]

predictions_collection = db["predictions"]

print("MongoDB connected successfully!")

# =========================
# HOME ROUTE
# =========================

@app.route('/')

def home():

    return "🌾 Rice Yield Forecasting API Running!"

# =========================
# PREDICTION ROUTE
# =========================

@app.route('/predict', methods=['POST'])

def predict():

    try:

        # Get request JSON
        data = request.get_json()

        # Feature order must match training
        features = [

            data['Area_Harvested'],
            data['Production'],

            data['Temperature'],
            data['Rainfall'],
            data['Humidity'],

            data['WindSpeed'],
            data['SolarRadiation'],

            data['Production_Per_Area'],
            data['Previous_Year_Yield'],
            data['Yield_Rolling_Mean'],

            data['NDVI_Mean'],
            data['NDVI_STD'],

            data['EVI_Mean'],
            data['EVI_STD']

        ]

        # Convert to numpy
        final_features = np.array(
            features
        ).reshape(1, -1)

        # Prediction
        prediction = model.predict(
            final_features
        )

        predicted_value = float(
            prediction[0]
        )

        # =========================
        # STORE IN DATABASE
        # =========================

        prediction_record = {

            "Country": data.get(
                "Country",
                "Unknown"
            ),

            "Area_Harvested":
                data['Area_Harvested'],

            "Production":
                data['Production'],

            "Temperature":
                data['Temperature'],

            "Rainfall":
                data['Rainfall'],

            "Humidity":
                data['Humidity'],

            "WindSpeed":
                data['WindSpeed'],

            "SolarRadiation":
                data['SolarRadiation'],

            "Production_Per_Area":
                data['Production_Per_Area'],

            "Previous_Year_Yield":
                data['Previous_Year_Yield'],

            "Yield_Rolling_Mean":
                data['Yield_Rolling_Mean'],

            "NDVI_Mean":
                data['NDVI_Mean'],

            "NDVI_STD":
                data['NDVI_STD'],

            "EVI_Mean":
                data['EVI_Mean'],

            "EVI_STD":
                data['EVI_STD'],

            "Predicted_Yield":
                predicted_value,

            "Timestamp":
                datetime.now().strftime(
                    "%Y-%m-%d %H:%M:%S"
                )

        }

        predictions_collection.insert_one(
            prediction_record
        )

        # Return response
        return jsonify({

            'Predicted Rice Yield':
                round(predicted_value * 100, 2)

        })

    except Exception as e:

        return jsonify({

            'Error': str(e)

        })

# =========================
# HISTORY ROUTE
# =========================

@app.route('/history', methods=['GET'])

def history():

    try:

        records = list(

            predictions_collection.find(

                {},

                {'_id': 0}

            )

        )

        return jsonify(records)

    except Exception as e:

        return jsonify({

            'Error': str(e)

        })

# =========================
# RUN SERVER
# =========================

if __name__ == '__main__':

    app.run(debug=True)