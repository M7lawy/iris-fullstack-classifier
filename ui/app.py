import os
import requests
import streamlit as st

API_URL = os.getenv("API_URL", "http://api:8000")

st.title("Iris Full-Stack Classifier")
st.write("Enter the four flower measurements in centimetres:")

sepal_length = st.number_input("Sepal Length (cm)", min_value=0.0, max_value=10.0, value=5.1, step=0.1)
sepal_width = st.number_input("Sepal Width (cm)", min_value=0.0, max_value=10.0, value=3.5, step=0.1)
petal_length = st.number_input("Petal Length (cm)", min_value=0.0, max_value=10.0, value=1.4, step=0.1)
petal_width = st.number_input("Petal Width (cm)", min_value=0.0, max_value=10.0, value=0.2, step=0.1)

if st.button("Predict"):
    payload = {
        "feature_array": [sepal_length, sepal_width, petal_length, petal_width]
    }
    try:
        response = requests.post(f"{API_URL}/predict", json=payload, timeout=10)
        response.raise_for_status()
        pred = response.json()["prediction"]
        st.success(f"Predicted Species: **{pred['class_name'].capitalize()}**")
    except requests.exceptions.RequestException as e:
        st.error(f"Error connecting to API: {e}")
