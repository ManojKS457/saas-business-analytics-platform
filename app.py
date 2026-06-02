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
from dashboard.user_data_dashboard import show_user_data_dashboard
from database.init_db import create_database
from utils.helpers import local_css, load_html, get_theme_css

# MUST call set_page_config first before any other Streamlit commands
st.set_page_config(
    page_title="SaaS Analytics",
    page_icon="📊",
    layout="wide"
)

initialize_session()
create_database()
local_css("assets/styles.css")

# Apply dark theme permanently
dark_theme_css = get_theme_css("dark")
st.markdown(dark_theme_css, unsafe_allow_html=True)

st.markdown(
    "<style>"
    "body { background-color: transparent; color: inherit; }"
    "section.main { padding-top: 1rem; background: inherit; }"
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
    if page == "Upload & Analyze":
        show_user_data_dashboard()
    elif page == "Dashboard":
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
    # Hide sidebar on landing page
    st.set_page_config(
        page_title="SaaS Analytics",
        page_icon="📊",
        layout="wide",
        initial_sidebar_state="collapsed"
    )
    
    st.markdown(load_html("assets/templates/landing.html"), unsafe_allow_html=True)

    # Use session state to track current page
    if "auth_page" not in st.session_state:
        st.session_state.auth_page = "login"

    # Top navigation buttons
    col1, col2 = st.columns(2)
    with col1:
        if st.button("Login", use_container_width=True, key="btn_login"):
            st.session_state.auth_page = "login"
    with col2:
        if st.button("Sign Up", use_container_width=True, key="btn_signup"):
            st.session_state.auth_page = "signup"

    if st.session_state.auth_page == "login":
        login_page()
        st.markdown("---")
        google_login()

    elif st.session_state.auth_page == "signup":
        signup_page()
        st.markdown("---")
        st.info("Or register instantly using Google.")
        google_login()