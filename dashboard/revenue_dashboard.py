import streamlit as st
from services.data_service import load_saas_sales
from components.charts import line_chart, bar_chart


def show_revenue():
    st.header("Revenue Intelligence")
    sales = load_saas_sales()

    st.markdown("### Revenue by Subregion")
    revenue_by_subregion = sales.groupby("Subregion")["Sales"].sum().reset_index().sort_values("Sales", ascending=False).head(10)
    st.plotly_chart(bar_chart(revenue_by_subregion, "Subregion", "Sales", "Top 10 Subregions by Revenue"), use_container_width=True)

    st.markdown("### Product Performance")
    product_summary = sales.groupby("Product")["Sales"].sum().reset_index().sort_values("Sales", ascending=False).head(12)
    st.plotly_chart(bar_chart(product_summary, "Product", "Sales", "Highest-Grossing Products"), use_container_width=True)

    st.markdown("### Revenue Trend")
    monthly = sales.groupby([sales["Order Date"].dt.to_period("M")])["Sales"].sum().reset_index()
    monthly["Order Date"] = monthly["Order Date"].dt.to_timestamp()
    st.plotly_chart(line_chart(monthly, "Order Date", "Sales", "Monthly Revenue Trend"), use_container_width=True)
