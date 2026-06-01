import streamlit as st
import numpy as np
import pandas as pd
from pathlib import Path
from sklearn.linear_model import LinearRegression
from services.data_service import load_saas_sales
from components.charts import line_chart
from ml_models.train_forecast import train_forecast_model
from ml_models.predict import predict_revenue_forecast
from ml_models.predict import predict_revenue_forecast


def show_forecast():
    st.header("Revenue Forecast")
    sales = load_saas_sales()

    forecast_model_path = Path("ml_models/saved_models/forecast_model.pkl")
    button_label = "Retrain forecast model" if forecast_model_path.exists() else "Train forecast model"
    if forecast_model_path.exists():
        st.success("Saved forecast model detected. Algorithmic revenue projection is available.")
    else:
        st.warning("No saved forecast model found. Train the model to enable model comparison.")

    if st.button(button_label):
        with st.spinner("Training revenue forecast model..."):
            train_forecast_model()
        st.success("Forecast model training is complete. Reloading dashboard...")
        st.experimental_rerun()

    st.sidebar.subheader("Forecast Settings")
    forecast_months = st.sidebar.slider("Forecast horizon (months)", min_value=3, max_value=12, value=6, step=1)
    selected_region = st.sidebar.selectbox("Region", ["All"] + sorted(sales["Region"].unique()))
    selected_industry = st.sidebar.selectbox("Industry", ["All"] + sorted(sales["Industry"].unique()))

    filtered = sales.copy()
    if selected_region != "All":
        filtered = filtered[filtered["Region"] == selected_region]
    if selected_industry != "All":
        filtered = filtered[filtered["Industry"] == selected_industry]

    if filtered.empty:
        st.warning("No sales data matches the selected region or industry. Adjust the filters.")
        return

    monthly = filtered.groupby([filtered["Order Date"].dt.to_period("M")])["Sales"].sum().reset_index()
    monthly["Order Date"] = monthly["Order Date"].dt.to_timestamp()
    monthly = monthly.sort_values("Order Date")

    monthly["MonthIndex"] = np.arange(len(monthly))
    X = monthly[["MonthIndex"]].values
    y = monthly["Sales"].values

    model = LinearRegression()
    model.fit(X, y)

    future_index = np.arange(len(monthly), len(monthly) + forecast_months).reshape(-1, 1)
    future_sales = model.predict(future_index)

    forecast_projection = pd.DataFrame({
        "Order Date": pd.date_range(start=monthly["Order Date"].iloc[-1] + pd.offsets.MonthBegin(1), periods=forecast_months, freq="ME"),
        "Sales": future_sales
    })
    forecast_projection["Type"] = "Projected"

    actual = monthly.copy()
    actual["Type"] = "Actual"

    combined = pd.concat([actual, forecast_projection], ignore_index=True)

    st.markdown("### Forecast configuration")
    st.write(f"Forecasting next **{forecast_months} months** for region **{selected_region}** and industry **{selected_industry}**.")

    st.markdown("### Historical revenue and projection")
    st.plotly_chart(line_chart(combined, "Order Date", "Sales", "Monthly Revenue Forecast", color="Type"), use_container_width=True)

    st.markdown("### Forecast table")
    st.dataframe(forecast_projection.rename(columns={"Sales": "Projected Revenue"}), use_container_width=True)

    st.markdown("---")
    st.markdown("### Custom Revenue Estimate")
    st.info("Use your own baseline, growth assumption, and seasonality to generate an interactive SaaS revenue forecast.")

    with st.form("custom_revenue_form"):
        col1, col2 = st.columns(2)
        with col1:
            baseline_revenue = st.number_input(
                "Baseline monthly revenue ($)",
                min_value=0.0,
                value=float(monthly["Sales"].iloc[-1]),
                step=100.0,
                format="%.2f"
            )
            expected_growth = st.slider("Expected monthly growth (%)", min_value=-20.0, max_value=30.0, value=5.0, step=0.5)
        with col2:
            seasonality = st.selectbox(
                "Seasonality impact",
                ["Normal", "High demand (+10%)", "Low demand (-10%)"]
            )
            compare_model = st.checkbox("Compare against forecast model", value=True)
        generate = st.form_submit_button("Estimate revenue")

    if generate:
        season_factor = 1.0
        if seasonality == "High demand (+10%)":
            season_factor = 1.10
        elif seasonality == "Low demand (-10%)":
            season_factor = 0.90

        future_dates = pd.date_range(
            start=monthly["Order Date"].iloc[-1] + pd.offsets.MonthBegin(1),
            periods=forecast_months,
            freq="ME"
        )

        projected_values = []
        current_value = baseline_revenue
        for _ in range(forecast_months):
            current_value = current_value * (1 + expected_growth / 100.0) * season_factor
            projected_values.append(current_value)

        custom_forecast = pd.DataFrame({
            "Order Date": future_dates,
            "Projected Revenue": projected_values
        })

        st.markdown("### Custom forecast results")
        st.plotly_chart(line_chart(custom_forecast, "Order Date", "Projected Revenue", "Custom Revenue Estimate"), use_container_width=True)
        st.dataframe(custom_forecast.rename(columns={"Projected Revenue": "Estimated Revenue"}), use_container_width=True)

        if compare_model:
            model_projection = predict_revenue_forecast(forecast_months)
            if model_projection is not None:
                model_forecast = pd.DataFrame({
                    "Order Date": future_dates,
                    "Estimated Revenue": model_projection,
                    "Type": "Model"
                })
                custom_compare = custom_forecast.copy()
                custom_compare["Type"] = "Custom"
                custom_compare = custom_compare.rename(columns={"Projected Revenue": "Estimated Revenue"})
                combined_compare = pd.concat([custom_compare, model_forecast], ignore_index=True)
                st.markdown("### Custom estimate vs trained model")
                st.plotly_chart(line_chart(combined_compare, "Order Date", "Estimated Revenue", "Forecast Comparison", color="Type"), use_container_width=True)
            else:
                st.warning("No trained forecast model is currently available for comparison.")

    st.markdown(
        "Adjust the custom estimate inputs to see potential revenue scenarios alongside the algorithmic forecast."
    )
