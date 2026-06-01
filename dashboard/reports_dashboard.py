import streamlit as st
import pandas as pd


def show_reports():
    st.header("Final Verdict & Recommendation")
    st.markdown(
        "### Dataset Comparison: SaaS Sales vs. IBM Telco Churn"
    )

    table = pd.DataFrame([
        ["Revenue Analytics", "✔", "Limited"],
        ["Profit Analytics", "✔", "✘"],
        ["Customer Analytics", "✔", "✔"],
        ["Product Analytics", "✔", "✘"],
        ["Churn Prediction", "✘", "✔"],
        ["Retention Analysis", "✘", "✔"],
        ["Forecasting", "✔", "Limited"],
        ["SaaS Business Insights", "✔", "Limited"]
    ], columns=["Requirement", "AWS SaaS Sales", "IBM Telco"])

    st.table(table)

    st.markdown("---")
    st.markdown(
        "For a professional `SaaS Business Analytics & Prediction Platform`, use both AWS SaaS sales and IBM Telco churn datasets together. "
        "This approach blends revenue analytics with customer retention and churn prediction to drive operational decisions."
    )
