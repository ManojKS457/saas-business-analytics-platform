import streamlit as st

from authentication.google_auth import google_login
from authentication.login import login_page
from authentication.signup import signup_page
from authentication.session_manager import (
    initialize_session,
    logout
)
from components.sidebar import sidebar_menu
from dashboard.analytics_dashboard import show_analytics
from dashboard.churn_dashboard import show_churn
from dashboard.dashboard_home import show_dashboard
from dashboard.forecast_dashboard import show_forecast
from dashboard.reports_dashboard import show_reports
from dashboard.revenue_dashboard import show_revenue
from database.init_db import create_database
from utils.helpers import local_css, load_html

initialize_session()
create_database()
local_css("assets/styles.css")

st.set_page_config(
    page_title="SaaS Analytics",
    page_icon="📊",
    layout="wide"
)

st.markdown(
    "<style>"
    "body { background-color: transparent; }"
    "section.main { padding-top: 1rem; }"
    "</style>",
    unsafe_allow_html=True
)

if st.session_state.logged_in:
    with st.sidebar:
        st.markdown("### Account")
        st.write(st.session_state.user.get("name"))
        st.write(st.session_state.user.get("email"))
        if st.button("Sign Out"):
            logout()
            st.success("You have been signed out.")
            st.rerun()

    page = sidebar_menu()
    if page == "Dashboard":
        show_dashboard()
    elif page == "Analytics":
        show_analytics()
    elif page == "Revenue":
        show_revenue()
    elif page == "Churn":
        show_churn()
    elif page == "Forecast":
        show_forecast()
    elif page == "Reports":
        show_reports()
    elif page == "Settings":
        st.header("Settings")
        st.info("Application settings and account options will be available here.")

else:
    st.markdown(load_html("assets/templates/landing.html"), unsafe_allow_html=True)

    menu = st.sidebar.selectbox(
        "Menu",
        [
            "Login",
            "Signup"
        ]
    )

    if menu == "Login":
        login_page()
        st.markdown("---")
        google_login()

    elif menu == "Signup":
        signup_page()
        st.markdown("---")
        st.info("Or register instantly using Google.")
        google_login()