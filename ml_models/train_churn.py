import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
import joblib
from pathlib import Path
from services.data_service import load_telco_churn


def train_churn_model():
    df = load_telco_churn()
    df = df.drop(columns=["customerID"], errors="ignore")
    
    le_dict = {}
    for col in df.select_dtypes(include="object").columns:
        if col != "Churn":
            le = LabelEncoder()
            df[col] = le.fit_transform(df[col].astype(str))
            le_dict[col] = le
    
    df["Churn"] = df["Churn"].map({"Yes": 1, "No": 0})
    
    X = df.drop("Churn", axis=1)
    y = df["Churn"]
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)
    
    accuracy = model.score(X_test, y_test)
    print(f"Churn Model Accuracy: {accuracy:.4f}")
    
    model_path = Path("ml_models/saved_models")
    model_path.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, model_path / "churn_model.pkl")
    joblib.dump(le_dict, model_path / "churn_encoders.pkl")
    
    return model
