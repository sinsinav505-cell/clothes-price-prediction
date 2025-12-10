from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd
import joblib

# Load trained pipeline
pipeline = joblib.load("clothes_price_model.pkl")

app = FastAPI(title="Clothes Price Prediction API")

# Input data model
class Item(BaseModel):
    Brand: str
    Category: str
    Color: str
    Material: str
    Size: str  # Add Size here (XS, S, M, L, XL, XXL)

# Root endpoint
@app.get("/")
def read_root():
    return {"message": "Clothes Price Prediction API is running."}

# Prediction endpoint
@app.post("/predict")
def predict_price(item: Item):
    # Convert Size from string to numeric
    size_mapping = {'XS':1, 'S':2, 'M':3, 'L':4, 'XL':5, 'XXL':6}
    item_dict = item.dict()
    item_dict['Size'] = size_mapping.get(item_dict['Size'], 3)  # default to 3 (M) if unknown

    # Convert input to DataFrame
    input_df = pd.DataFrame([item_dict])
    
    # Predict
    prediction = pipeline.predict(input_df)[0]
    
    return {"predicted_price": round(prediction, 2)}
