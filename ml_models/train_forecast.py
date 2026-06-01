import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import StandardScaler
import joblib
from pathlib import Path
from services.data_service import load_saas_sales


def train_forecast_model():
    df = load_saas_sales()
    
    monthly = df.groupby(pd.Grouper(key="Order Date", freq="ME"))["Sales"].sum().reset_index()
    monthly = monthly.sort_values("Order Date")
    monthly["MonthIndex"] = np.arange(len(monthly))
    
    X = monthly[["MonthIndex"]].values
    y = monthly["Sales"].values
    
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    
    model = LinearRegression()
    model.fit(X_scaled, y)
    
    score = model.score(X_scaled, y)
    print(f"Forecast Model R² Score: {score:.4f}")
    
    model_path = Path("ml_models/saved_models")
    model_path.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, model_path / "forecast_model.pkl")
    joblib.dump(scaler, model_path / "forecast_scaler.pkl")
    
    return model
