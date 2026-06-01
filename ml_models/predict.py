import joblib
import pandas as pd
import numpy as np
from pathlib import Path


def load_churn_model():
    model_path = Path("ml_models/saved_models/churn_model.pkl")
    if model_path.exists():
        return joblib.load(model_path)
    return None


def load_churn_encoders():
    encoders_path = Path("ml_models/saved_models/churn_encoders.pkl")
    if encoders_path.exists():
        return joblib.load(encoders_path)
    return {}


def predict_churn(features: pd.DataFrame):
    model = load_churn_model()
    if model is None:
        return None
    
    encoders = load_churn_encoders()
    data = features.copy()
    for col, le in encoders.items():
        if col in data.columns:
            data[col] = data[col].astype(str)
            data[col] = le.transform(data[col])
    
    predictions = model.predict(data)
    probabilities = None
    if hasattr(model, "predict_proba"):
        probabilities = model.predict_proba(data)[:, 1]
    
    return {"predictions": predictions, "probabilities": probabilities}


def predict_revenue_forecast(periods: int = 6):
    model_path = Path("ml_models/saved_models/forecast_model.pkl")
    scaler_path = Path("ml_models/saved_models/forecast_scaler.pkl")
    
    if not model_path.exists() or not scaler_path.exists():
        return None
    
    model = joblib.load(model_path)
    scaler = joblib.load(scaler_path)

    df = pd.read_csv("datasets/raw/saas_sales.csv", parse_dates=["Order Date"], dayfirst=False)
    monthly = df.groupby(pd.Grouper(key="Order Date", freq="ME"))["Sales"].sum().reset_index()
    last_month_index = len(monthly) - 1

    future_indices = np.arange(last_month_index + 1, last_month_index + periods + 1).reshape(-1, 1)
    future_indices_scaled = scaler.transform(future_indices)
    
    forecasts = model.predict(future_indices_scaled)
    return forecasts
