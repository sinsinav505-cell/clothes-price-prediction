import streamlit as st
import requests  # To send input to FastAPI
import pandas as pd

st.title("Clothes Price Prediction")

st.write("Enter the details of the clothing item to predict its price.")

# 1️⃣ User inputs
brand = st.selectbox("Brand", ["Nike", "Adidas", "Puma", "Reebok", "Under Armour", "New Balance", "Other"])
category = st.selectbox("Category", ["Dress", "Jeans", "Shoes", "Sweater", "Jacket", "Other"])
color = st.selectbox("Color", ["White", "Black", "Red", "Blue", "Green", "Yellow", "Other"])
material = st.selectbox("Material", ["Cotton", "Silk", "Denim", "Wool", "Nylon", "Polyester", "Other"])
size = st.selectbox("Size", ["XS", "S", "M", "L", "XL", "XXL"])

# 2️⃣ When user clicks Predict
if st.button("Predict Price"):
    # Create input JSON
    input_data = {
        "Brand": brand,
        "Category": category,
        "Color": color,
        "Material": material,
        "Size": size
    }

    # 3️⃣ Send request to FastAPI server
    response = requests.post("http://127.0.0.1:8000/predict", json=input_data)

    # 4️⃣ Display result
    if response.status_code == 200:
        prediction = response.json()["predicted_price"]
        st.success(f"Predicted Price: ${prediction}")
    else:
        st.error("Error predicting price. Make sure FastAPI is running.")
