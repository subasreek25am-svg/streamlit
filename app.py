import streamlit as st
import pandas as pd
import joblib

# Load trained model
model = joblib.load("smartphone_model.pkl")

# Website title
st.title("📱 Smartphone Price Prediction")
st.write("Predict smartphone prices using Machine Learning.")

st.header("Enter Smartphone Specifications")

# Input fields
ram = st.number_input("RAM (GB)", min_value=1, value=8)

rom = st.number_input("Internal Memory (GB)", min_value=1, value=128)

battery = st.number_input("Battery Capacity (mAh)", min_value=1, value=5000)

screen = st.number_input("Screen Size (inches)", min_value=1.0, value=6.5)

refresh = st.number_input("Refresh Rate (Hz)", min_value=1, value=120)

cores = st.number_input("Processor Cores", min_value=1, value=8)

speed = st.number_input("Processor Speed (GHz)", min_value=0.1, value=2.5)

# Prediction
if st.button("Predict Price"):

    data = pd.DataFrame({
        'ram_capacity': [ram],
        'internal_memory': [rom],
        'battery_capacity': [battery],
        'screen_size': [screen],
        'refresh_rate': [refresh],
        'num_cores': [cores],
        'processor_speed': [speed]
    })

    prediction = model.predict(data)

    st.success("Predicted Smartphone Price")

    st.subheader(f"₹ {prediction[0]:,.2f}")
