import streamlit as st
import pandas as pd
from pathlib import Path
from services.data_service import load_telco_churn
from components.charts import bar_chart, pie_chart
from ml_models.predict import predict_churn
from ml_models.train_churn import train_churn_model


def _churn_risk_score(inputs: dict) -> float:
    score = 0.15
    if inputs["Contract"] == "Month-to-month":
        score += 0.18
    elif inputs["Contract"] == "Two year":
        score -= 0.06
    if inputs["InternetService"] == "Fiber optic":
        score += 0.12
    if inputs["OnlineSecurity"] == "No":
        score += 0.12
    if inputs["TechSupport"] == "No":
        score += 0.10
    if inputs["PaperlessBilling"] == "Yes":
        score += 0.06
    if inputs["PaymentMethod"] == "Electronic check":
        score += 0.08
    if inputs["SeniorCitizen"] == 1:
        score += 0.05
    if inputs["tenure"] < 12:
        score += 0.04
    if inputs["MonthlyCharges"] > 75:
        score += 0.04
    if inputs["StreamingTV"] == "Yes":
        score += 0.03
    if inputs["StreamingMovies"] == "Yes":
        score += 0.03
    return min(0.92, max(0.05, score))


def show_churn():
    st.header("Churn Prediction & Retention")
    churn = load_telco_churn()

    churn_rate = churn["Churn"].map({"Yes": 1, "No": 0}).mean() * 100
    st.metric("Overall Churn Rate", f"{churn_rate:.1f}%")

    churn_model_path = Path("ml_models/saved_models/churn_model.pkl")
    button_label = "Retrain churn model" if churn_model_path.exists() else "Train churn model"
    if churn_model_path.exists():
        st.success("Saved churn model detected. Prediction mode is enabled.")
    else:
        st.warning("No saved churn model found. Train the model to enable full churn predictions.")

    if st.button(button_label):
        with st.spinner("Training churn model..."):
            train_churn_model()
        st.success("Churn model training is complete. Reloading dashboard...")
        st.experimental_rerun()

    st.markdown("### Churn by Contract Type")
    contract_summary = churn.groupby("Contract")["Churn"].apply(lambda x: (x == "Yes").mean() * 100).reset_index(name="Churn Rate")
    st.plotly_chart(bar_chart(contract_summary, "Contract", "Churn Rate", "Churn Rate by Contract"), use_container_width=True)

    st.markdown("### Customer Segments at Risk")
    segment_summary = churn.groupby("InternetService")["Churn"].apply(lambda x: (x == "Yes").mean() * 100).reset_index(name="Churn Rate")
    st.plotly_chart(pie_chart(segment_summary, "InternetService", "Churn Rate", "Churn Risk by Internet Service"), use_container_width=True)

    st.markdown("---")
    st.markdown("### Churn Risk Calculator")
    st.info("Enter customer profile details to estimate churn risk for a new customer.")

    with st.form("churn_risk_form"):
        left, right = st.columns(2)
        with left:
            gender = st.selectbox("Gender", sorted(churn["gender"].unique()))
            senior_citizen = st.selectbox("Senior Citizen", [0, 1], format_func=lambda x: "Yes" if x == 1 else "No")
            partner = st.selectbox("Partner", sorted(churn["Partner"].unique()))
            dependents = st.selectbox("Dependents", sorted(churn["Dependents"].unique()))
            tenure = st.slider("Tenure (months)", min_value=0, max_value=int(churn["tenure"].max()), value=12)
            phone_service = st.selectbox("Phone Service", sorted(churn["PhoneService"].unique()))
            multiple_lines = st.selectbox("Multiple Lines", sorted(churn["MultipleLines"].unique()))
        with right:
            internet_service = st.selectbox("Internet Service", sorted(churn["InternetService"].unique()))
            online_security = st.selectbox("Online Security", sorted(churn["OnlineSecurity"].unique()))
            online_backup = st.selectbox("Online Backup", sorted(churn["OnlineBackup"].unique()))
            device_protection = st.selectbox("Device Protection", sorted(churn["DeviceProtection"].unique()))
            tech_support = st.selectbox("Tech Support", sorted(churn["TechSupport"].unique()))
            streaming_tv = st.selectbox("Streaming TV", sorted(churn["StreamingTV"].unique()))
            streaming_movies = st.selectbox("Streaming Movies", sorted(churn["StreamingMovies"].unique()))
            contract = st.selectbox("Contract", sorted(churn["Contract"].unique()))
            paperless_billing = st.selectbox("Paperless Billing", sorted(churn["PaperlessBilling"].unique()))
            payment_method = st.selectbox("Payment Method", sorted(churn["PaymentMethod"].unique()))
            monthly_charges = st.number_input("Monthly Charges", min_value=0.0, value=float(churn["MonthlyCharges"].median()), step=1.0)
            total_charges = st.number_input("Total Charges", min_value=0.0, value=float(churn["TotalCharges"].median()), step=1.0)
        submit = st.form_submit_button("Calculate churn risk")

    if submit:
        customer_data = {
            "gender": gender,
            "SeniorCitizen": senior_citizen,
            "Partner": partner,
            "Dependents": dependents,
            "tenure": tenure,
            "PhoneService": phone_service,
            "MultipleLines": multiple_lines,
            "InternetService": internet_service,
            "OnlineSecurity": online_security,
            "OnlineBackup": online_backup,
            "DeviceProtection": device_protection,
            "TechSupport": tech_support,
            "StreamingTV": streaming_tv,
            "StreamingMovies": streaming_movies,
            "Contract": contract,
            "PaperlessBilling": paperless_billing,
            "PaymentMethod": payment_method,
            "MonthlyCharges": monthly_charges,
            "TotalCharges": total_charges,
        }
        input_df = pd.DataFrame([customer_data])
        prediction = predict_churn(input_df)
        heuristic_score = _churn_risk_score(customer_data)

        if prediction is not None and prediction["probabilities"] is not None:
            risk_pct = prediction["probabilities"][0] * 100
            classification = "High" if prediction["predictions"][0] == 1 else "Moderate" if risk_pct > 40 else "Low"
            st.success(f"Estimated churn risk: **{risk_pct:.1f}%** ({classification})")
            st.write("Model predicted churn:", "Yes" if prediction["predictions"][0] == 1 else "No")
            st.write(f"Rule-based risk estimate: **{heuristic_score * 100:.1f}%**")
        else:
            st.warning("Churn model is not available yet. Showing heuristic risk estimate.")
            st.info(f"Rule-based churn risk estimate: **{heuristic_score * 100:.1f}%**")

    st.markdown("---")
    st.markdown(
        "This page uses the Telco churn dataset to highlight high-risk segments and to estimate churn risk for a custom customer profile."
    )
