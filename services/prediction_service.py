import pandas as pd
from ml_models.predict import predict_churn as ml_predict_churn, predict_revenue_forecast as ml_predict_revenue_forecast


def predict_churn(data: pd.DataFrame):
    return ml_predict_churn(data)


def predict_revenue(periods: int = 6):
    return ml_predict_revenue_forecast(periods)
