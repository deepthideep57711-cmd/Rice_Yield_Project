# 🌾 Rice Yield Forecasting System

## Overview

The Rice Yield Forecasting System is a Machine Learning and Remote Sensing based web application developed to predict rice yield potential using climate, agricultural, and vegetation data.

The system integrates:

* Climate Parameters
* Agricultural Production Data
* NDVI Satellite Features
* EVI Satellite Features
* Machine Learning Models
* Interactive Dashboard

The application helps farmers, researchers, and agricultural organizations make informed decisions regarding crop productivity and yield forecasting.

---

## Features

### 🌍 Country Selection

Users can select different countries for yield prediction.

### 📊 Field Condition Overview

Displays:

* Crop Health
* Water Availability
* Vegetation Strength

### 🌾 Rice Yield Prediction

Predicts rice yield potential using a trained Machine Learning model.

### 🤖 Smart Farming Recommendations

Provides recommendations based on:

* Rainfall
* Temperature
* Vegetation Health
* Predicted Yield

### ⚠ Crop Risk Assessment

Evaluates production risk levels.

### 🧠 AI Agricultural Advisor

Generates actionable suggestions to improve crop productivity.

### 📈 Prediction History

Stores and displays previous prediction records using MongoDB.

---

## Technologies Used

### Frontend

* Streamlit
* Python
* Pandas
* Requests

### Backend

* Flask API
* MongoDB

### Machine Learning

* Random Forest Regressor
* Feature Engineering
* Hyperparameter Tuning

### Remote Sensing

* Google Earth Engine
* NDVI
* EVI
* Satellite Data Processing

---

## Project Workflow

1. Data Collection
2. Climate Data Integration
3. Satellite Feature Extraction
4. Data Cleaning and Feature Engineering
5. Model Training
6. Prediction Generation
7. Recommendation System
8. Dashboard Visualization

---

## Running the Application

Install dependencies:

```bash
pip install -r requirements.txt
```

Start Streamlit:

```bash
streamlit run app.py
```

---

## Author

Deepthi

Data Science Student

Rice Yield Forecasting using Spatio-Temporal Climate Pattern Modeling and Machine Learning.
