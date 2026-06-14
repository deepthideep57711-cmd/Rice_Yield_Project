import streamlit as st
import requests
import pandas as pd
import os

# =========================
# PAGE CONFIG
# =========================

st.set_page_config(

    page_title="Rice Yield Forecasting",

    page_icon="🌾",

    layout="wide"

)

# =========================
# CUSTOM CSS
# =========================

st.markdown("""
<style>

/* Background */
.stApp {

    background: linear-gradient(
        to right,
        #e8f5e9,
        #f1f8e9
    );

    color: #1b4332;
}

/* Main Title */
.main-title {

    font-size: 50px;
    font-weight: bold;
    color: #2d6a4f;
    text-align: center;
}

/* Subtitle */
.sub-title {

    font-size: 22px;
    text-align: center;
    color: #40916c;
    margin-bottom: 25px;
}

/* Country Banner */
.country-banner {

    background-color: #d8f3dc;

    padding: 15px;

    border-radius: 12px;

    text-align: center;

    font-size: 28px;

    font-weight: bold;

    color: #1b4332;

    margin-bottom: 25px;

    box-shadow: 2px 2px 10px rgba(0,0,0,0.1);
}

/* Prediction Box */
.prediction-box {

    background-color: #d8f3dc;

    padding: 25px;

    border-radius: 15px;

    text-align: center;

    font-size: 32px;

    font-weight: bold;

    color: #1b4332;

    box-shadow: 2px 2px 10px rgba(0,0,0,0.2);
}

/* Sidebar */
section[data-testid="stSidebar"] {

    background-color: #2d6a4f;
}

/* Sidebar Text */
section[data-testid="stSidebar"] * {

    color: white;
}

/* Buttons */
.stButton > button {

    background-color: #40916c;

    color: white;

    font-size: 20px;

    border-radius: 10px;

    height: 60px;

    width: 100%;

    border: none;
}

.stButton > button:hover {

    background-color: #1b4332;

    color: white;
}

/* Metric Cards */
.metric-card {

    background-color: white;

    padding: 20px;

    border-radius: 15px;

    text-align: center;

    box-shadow: 2px 2px 10px rgba(0,0,0,0.1);
}

</style>
""", unsafe_allow_html=True)

# =========================
# TITLE
# =========================

st.markdown(

    '<p class="main-title">🌾 Rice Yield Forecasting System</p>',

    unsafe_allow_html=True

)

st.markdown(

    '<p class="sub-title">'
    'Spatio-Temporal Climate Pattern Modeling '
    'using Machine Learning & Remote Sensing'
    '</p>',

    unsafe_allow_html=True

)

# =========================
# SIDEBAR
# =========================

st.sidebar.title("🌍 Input Parameters")

st.sidebar.markdown(
    "Adjust climate and vegetation parameters"
)

# =========================
# LOAD COUNTRIES
# =========================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

country_df = pd.read_csv(
    os.path.join(BASE_DIR, "countries.csv")
)

countries = country_df['Country'].tolist()

# =========================
# COUNTRY DROPDOWN
# =========================

selected_country = st.sidebar.selectbox(

    "🌍 Select Country",

    countries

)

# =========================
# COUNTRY DISPLAY
# =========================

st.markdown(

    f"""
    <div class="country-banner">
    🌍 Selected Country: {selected_country}
    </div>
    """,

    unsafe_allow_html=True

)

# =========================
# INPUT SLIDERS
# =========================

Area_Harvested = st.sidebar.slider(
    "Area Harvested",
    0.0,
    1.0,
    0.2
)

Production = st.sidebar.slider(
    "Production",
    0.0,
    1.0,
    0.3
)

Temperature = st.sidebar.slider(
    "Temperature",
    0.0,
    1.0,
    0.5
)

Rainfall = st.sidebar.slider(
    "Rainfall",
    0.0,
    1.0,
    0.5
)

Humidity = st.sidebar.slider(
    "Humidity",
    0.0,
    1.0,
    0.6
)

WindSpeed = st.sidebar.slider(
    "Wind Speed",
    0.0,
    1.0,
    0.4
)

SolarRadiation = st.sidebar.slider(
    "Solar Radiation",
    0.0,
    1.0,
    0.5
)

Production_Per_Area = st.sidebar.slider(
    "Production Per Area",
    0.0,
    1.0,
    0.5
)

Previous_Year_Yield = st.sidebar.slider(
    "Previous Year Yield",
    0.0,
    1.0,
    0.5
)

Yield_Rolling_Mean = st.sidebar.slider(
    "Yield Rolling Mean",
    0.0,
    1.0,
    0.5
)

NDVI_Mean = st.sidebar.slider(
    "NDVI Mean",
    0.0,
    1.0,
    0.7
)

NDVI_STD = st.sidebar.slider(
    "NDVI STD",
    0.0,
    1.0,
    0.2
)

EVI_Mean = st.sidebar.slider(
    "EVI Mean",
    0.0,
    1.0,
    0.6
)

EVI_STD = st.sidebar.slider(
    "EVI STD",
    0.0,
    1.0,
    0.2
)

# =========================
# INPUT DATA
# =========================

input_data = {

    "Country": selected_country,

    "Area_Harvested": Area_Harvested,
    "Production": Production,

    "Temperature": Temperature,
    "Rainfall": Rainfall,
    "Humidity": Humidity,

    "WindSpeed": WindSpeed,
    "SolarRadiation": SolarRadiation,

    "Production_Per_Area": Production_Per_Area,
    "Previous_Year_Yield": Previous_Year_Yield,
    "Yield_Rolling_Mean": Yield_Rolling_Mean,

    "NDVI_Mean": NDVI_Mean,
    "NDVI_STD": NDVI_STD,

    "EVI_Mean": EVI_Mean,
    "EVI_STD": EVI_STD

}

# =========================
# METRICS
# =========================

st.subheader("📊 Field Condition Overview")

col1, col2, col3 = st.columns(3)

with col1:

    st.metric(

        "🌿 Crop Health",

        f"{NDVI_Mean*100:.0f}%"

    )

with col2:

    st.metric(

        "💧 Water Availability",

        f"{Rainfall*100:.0f}%"

    )

with col3:

    st.metric(

        "🌱 Vegetation Strength",

        f"{EVI_Mean*100:.0f}%"

    )

st.markdown("<br>", unsafe_allow_html=True)

# =========================
# PREDICT BUTTON
# =========================

if st.button("🚀 Predict Rice Yield"):

    try:

        response = requests.post(

             "https://rice-yield-api.onrender.com/predict",

            json=input_data

        )

        prediction = response.json()

        predicted_value = prediction[
            'Predicted Rice Yield'
        ]

        yield_percent = predicted_value

        if yield_percent >= 80:

            status = "🟢 Excellent Yield Potential"

        elif yield_percent >= 60:

            status = "🟡 Good Yield Potential"

        elif yield_percent >= 40:

            status = "🟠 Moderate Yield Potential"

        else:

            status = "🔴 Low Yield Potential"

        st.markdown(

             f"""
            <div class="prediction-box">

            🌾 Predicted Yield Potential

            <br><br>

            {yield_percent:.2f}%

            <br><br>

            {status}

            </div>
            """,

            unsafe_allow_html=True

        )


# =========================
# SMART RECOMMENDATIONS
# =========================

        recommendations = []

        if Rainfall < 0.4:

            recommendations.append(
            "💧 Irrigation recommended. Rainfall levels are low."
            )

        if Temperature > 0.7:

            recommendations.append(
            "🌡 High temperature detected. Consider heat-resistant rice varieties."
            )

        if NDVI_Mean < 0.5:

            recommendations.append(
            "🌿 Crop health appears weak. Improve nutrient and fertilizer management."
            )

        if EVI_Mean < 0.5:

            recommendations.append(
            "🌱 Vegetation strength is low. Monitor crop growth carefully."
            )

        if yield_percent < 50:

            recommendations.append(
            "⚠ Yield potential is low. Focus on irrigation, soil health and crop monitoring."
        )

        st.subheader("🤖 Smart Farming Recommendations")

        if recommendations:

            for rec in recommendations:

                st.success(rec)

        else:

            st.success(
            "✅ Current agricultural conditions are favorable."
            )

# =========================
# RISK ASSESSMENT
# =========================

        st.subheader("⚠ Crop Risk Assessment")

        if yield_percent >= 80:

            st.success(
            "Low Risk: Current conditions support healthy rice production."
        )

        elif yield_percent >= 60:

            st.info(
            "Moderate Risk: Continue monitoring rainfall and vegetation conditions."
            )

        else:

            st.error(
            "High Risk: Immediate intervention may be required to improve yield."
            )

# =========================
# AI AGRICULTURAL ADVISOR
# =========================

        st.subheader("🧠 AI Agricultural Advisor")

        if yield_percent >= 80:

            st.info(
            """
            Environmental and vegetation conditions are highly favorable.
            Maintain current irrigation and nutrient management practices.
            """
            )

        elif yield_percent >= 60:

            st.info(
            """
            Rice production is expected to be satisfactory.
            Focus on regular crop monitoring and water management.
            """
            )

        else:

            st.info(
            """
            Rice yield may be negatively affected.
            Improve irrigation schedules, nutrient supply,
            and crop health monitoring.
            """
            )
    except Exception as e:

        st.error(f"Error: {e}")

# =========================
# PREDICTION HISTORY
# =========================

st.markdown("---")

st.subheader("📊 Prediction History")

try:

    history_response = requests.get(

       "https://rice-yield-api.onrender.com/history"


    )

    history_data = history_response.json()

    if history_data:

        history_df = pd.DataFrame(
            history_data
        )

        st.dataframe(

            history_df,

            use_container_width=True

        )

    else:

        st.warning(
            "No prediction history available."
        )

except Exception as e:

    st.error(f"History Error: {e}")

# =========================
# FOOTER
# =========================

st.markdown("---")

st.markdown(
    """
    <center>
    🌍 Remote Sensing + Climate Analytics + Machine Learning 🌾
    </center>
    """,
    unsafe_allow_html=True
)