import streamlit as st
from services.data_service import load_saas_sales, load_telco_churn
from components.charts import bar_chart, line_chart, pie_chart


def show_analytics():
    st.header("Revenue & Customer Analytics")
    sales = load_saas_sales()
    churn = load_telco_churn()

    st.sidebar.subheader("Analytics Filters")
    min_date = sales["Order Date"].min().date()
    max_date = sales["Order Date"].max().date()

    start_date = st.sidebar.date_input("Start date", min_date, min_value=min_date, max_value=max_date)
    end_date = st.sidebar.date_input("End date", max_date, min_value=min_date, max_value=max_date)
    selected_regions = st.sidebar.multiselect("Regions", sorted(sales["Region"].unique()), default=sorted(sales["Region"].unique()))
    selected_industries = st.sidebar.multiselect("Industries", sorted(sales["Industry"].unique()), default=sorted(sales["Industry"].unique()))
    selected_products = st.sidebar.multiselect("Products", sorted(sales["Product"].unique()), default=sorted(sales["Product"].unique()))

    st.sidebar.subheader("Churn Filters")
    selected_contracts = st.sidebar.multiselect("Contracts", sorted(churn["Contract"].unique()), default=sorted(churn["Contract"].unique()))
    selected_services = st.sidebar.multiselect("Internet Services", sorted(churn["InternetService"].unique()), default=sorted(churn["InternetService"].unique()))

    filtered_sales = sales[
        (sales["Order Date"].dt.date >= start_date) &
        (sales["Order Date"].dt.date <= end_date) &
        sales["Region"].isin(selected_regions) &
        sales["Industry"].isin(selected_industries) &
        sales["Product"].isin(selected_products)
    ]

    filtered_churn = churn[
        churn["Contract"].isin(selected_contracts) &
        churn["InternetService"].isin(selected_services)
    ]

    if filtered_sales.empty:
        st.warning("No SaaS sales match the selected filters. Adjust the date range or categories.")
        return

    st.markdown("### Filtered Revenue Summary")
    total_revenue = filtered_sales["Sales"].sum()
    total_profit = filtered_sales["Profit"].sum()
    total_orders = filtered_sales["Order ID"].nunique()
    total_customers = filtered_sales["Customer ID"].nunique()

    st.metric("Filtered Revenue", f"${total_revenue:,.0f}")
    st.metric("Filtered Profit", f"${total_profit:,.0f}")
    st.metric("Filtered Orders", f"{total_orders:,}")
    st.metric("Filtered Customers", f"{total_customers:,}")

    st.markdown("### Sales by Region")
    region_sales = filtered_sales.groupby("Region")["Sales"].sum().reset_index().sort_values("Sales", ascending=False)
    st.plotly_chart(bar_chart(region_sales, "Region", "Sales", "Revenue by Region"), use_container_width=True)

    c1, c2 = st.columns(2)
    with c1:
        st.markdown("### Top Industries")
        industry_sales = filtered_sales.groupby("Industry")["Sales"].sum().reset_index().sort_values("Sales", ascending=False).head(8)
        st.plotly_chart(bar_chart(industry_sales, "Industry", "Sales", "Top Industries by Revenue"), use_container_width=True)

    with c2:
        st.markdown("### Revenue Trend")
        trend = filtered_sales.groupby([filtered_sales["Order Date"].dt.to_period("M")])["Sales"].sum().reset_index()
        trend["Order Date"] = trend["Order Date"].dt.to_timestamp()
        st.plotly_chart(line_chart(trend, "Order Date", "Sales", "Monthly Revenue Trend"), use_container_width=True)

    st.markdown("### Churn Distribution")
    churn_share = filtered_churn["Churn"].value_counts().rename_axis("Churn").reset_index(name="Count")
    st.plotly_chart(pie_chart(churn_share, "Churn", "Count", "Customer Churn Distribution"), use_container_width=True)

    st.markdown("---")
    st.markdown(
        "Use these filters to shape SaaS analytics and see the impact of your selected region, industry, and product on revenue and churn trends."
    )
