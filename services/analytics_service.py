import pandas as pd
from services.data_service import load_saas_sales, load_telco_churn


def get_revenue_by_region():
    sales = load_saas_sales()
    return sales.groupby("Region")["Sales"].sum().sort_values(ascending=False)


def get_top_products(n=10):
    sales = load_saas_sales()
    return sales.groupby("Product")["Sales"].sum().sort_values(ascending=False).head(n)


def get_profit_margin():
    sales = load_saas_sales()
    total_sales = sales["Sales"].sum()
    total_profit = sales["Profit"].sum()
    return (total_profit / total_sales * 100) if total_sales > 0 else 0


def get_customer_lifetime_value():
    sales = load_saas_sales()
    total_revenue = sales["Sales"].sum()
    unique_customers = sales["Customer ID"].nunique()
    return total_revenue / unique_customers if unique_customers > 0 else 0


def get_churn_by_segment():
    churn = load_telco_churn()
    return churn.groupby("InternetService")["Churn"].apply(lambda x: (x == "Yes").sum() / len(x) * 100)
