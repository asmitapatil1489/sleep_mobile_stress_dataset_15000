
import os
import requests
import streamlit as st

# API URL
API_URL = os.getenv(
    "API_URL",
    "http://127.0.0.1:8000"
)

# Page settings
st.set_page_config(
    page_title="Sleep Quality Prediction",
    page_icon="🌙",
    layout="centered"
)

# Application title
st.title("🌙 Sleep Quality Prediction")

st.write(
    "Machine Learning Based Sleep Quality Prediction System"
)

st.divider()

# Fixed input values
data = {
    "stress_level": 5.0,
    "phone_usage_before_sleep_minutes": 60,
    "daily_screen_time_hours": 5.0,
    "sleep_duration_hours": 7.0,
    "notifications_received_per_day": 100,
    "physical_activity_minutes": 30
}

# Display input values
st.subheader("Prediction Input Details")

st.text("Stress Level: 5.0")
st.text("Phone Usage Before Sleep: 60 minutes")
st.text("Daily Screen Time: 5 hours")
st.text("Sleep Duration: 7 hours")
st.text("Notifications Per Day: 100")
st.text("Physical Activity: 30 minutes")

st.divider()

# Predict button
if st.button("Predict", use_container_width=True):

    try:
        response = requests.post(
            f"{API_URL}/predict",
            json=data,
            timeout=30
        )

        response.raise_for_status()

        result = response.json()

        st.success("Prediction Completed Successfully!")

        st.metric(
            label="Predicted Sleep Quality Score",
            value=result[
                "predicted_sleep_quality_score"
            ]
        )

    except requests.RequestException as e:

        st.error(f"API Error: {e}")
