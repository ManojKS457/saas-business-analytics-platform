import streamlit as st
from services.data_service import saas_summary, churn_summary
from components.charts import line_chart
from utils.helpers import load_html


def show_dashboard():
    st.markdown(load_html("assets/templates/dashboard.html"), unsafe_allow_html=True)

    saas = saas_summary()
    churn = churn_summary()

    st.markdown(
        "<div class='card-grid'>"
        f"<div class='metric-card'><h3>Total Revenue</h3><p class='metric-value'>${saas['total_revenue']:,.0f}</p></div>"
        f"<div class='metric-card'><h3>Total Profit</h3><p class='metric-value'>${saas['total_profit']:,.0f}</p></div>"
        f"<div class='metric-card'><h3>Total Customers</h3><p class='metric-value'>{saas['total_customers']:,}</p></div>"
        f"<div class='metric-card'><h3>Telco Churn Rate</h3><p class='metric-value'>{churn['churn_rate']:.1f}%</p></div>"
        "</div>",
        unsafe_allow_html=True
    )

    st.markdown("### Monthly Revenue Trend")
    st.plotly_chart(line_chart(saas["monthly_sales"], "Order Date", "Sales", "Monthly SaaS Revenue"), use_container_width=True)

    churn_by_contract = churn["contract_counts"].reset_index()
    churn_by_contract.columns = ["Contract", "Count"]
    st.markdown("### Churn Dataset Snapshot")
    st.dataframe(churn_by_contract, use_container_width=True)

    st.markdown("---")
    st.markdown(
        "This dashboard pulls both the SaaS sales dataset and the IBM Telco churn dataset to deliver revenue, retention, and customer analytics in one professional interface."
    )
