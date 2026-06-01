import pandas as pd
from functools import lru_cache

SAAS_SALES_PATH = "datasets/raw/saas_sales.csv"
TELCO_CHURN_PATH = "datasets/raw/telco_customer_churn.csv"


@lru_cache(maxsize=2)
def load_saas_sales():
    df = pd.read_csv(SAAS_SALES_PATH, parse_dates=["Order Date"], dayfirst=False)
    df["Sales"] = pd.to_numeric(df["Sales"], errors="coerce").fillna(0)
    df["Profit"] = pd.to_numeric(df["Profit"], errors="coerce").fillna(0)
    df["Quantity"] = pd.to_numeric(df["Quantity"], errors="coerce").fillna(0)
    return df


@lru_cache(maxsize=2)
def load_telco_churn():
    df = pd.read_csv(TELCO_CHURN_PATH)
    df["MonthlyCharges"] = pd.to_numeric(df["MonthlyCharges"], errors="coerce").fillna(0)
    df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce").fillna(0)
    return df


def saas_summary():
    df = load_saas_sales()
    monthly = df.groupby(pd.Grouper(key="Order Date", freq="ME"))["Sales"].sum().reset_index()
    return {
        "total_revenue": df["Sales"].sum(),
        "total_profit": df["Profit"].sum(),
        "total_orders": df["Order ID"].nunique(),
        "total_customers": df["Customer ID"].nunique(),
        "monthly_sales": monthly
    }


def churn_summary():
    df = load_telco_churn()
    churn_rate = df["Churn"].map({"Yes": 1, "No": 0}).mean() * 100
    active = df.shape[0] - df["Churn"].eq("Yes").sum()
    return {
        "customer_count": df.shape[0],
        "churn_rate": churn_rate,
        "active_customers": active,
        "monthly_avg": df["MonthlyCharges"].mean(),
        "contract_counts": df["Contract"].value_counts()
    }
