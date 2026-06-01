import streamlit as st
from authentication.session_manager import set_user_session
from database.db_connection import SessionLocal
from database.queries import get_user_by_email
from services.auth_service import verify_password
from utils.helpers import load_html


def login_page():

    st.markdown(load_html("assets/templates/login.html"), unsafe_allow_html=True)
    st.markdown("### Login")
    st.markdown("Use your email and password to sign in, or continue with Google below.")

    email = st.text_input("Email")
    password = st.text_input(
        "Password",
        type="password"
    )

    if st.button("Login"):
        if not email or not password:
            st.error("Please enter both email and password.")
            return

        with SessionLocal() as db:
            user = get_user_by_email(db, email.lower())
            if not user:
                st.error("No account found for that email.")
                return

            if not user.password:
                st.error("This account uses Google login. Please sign in with Google.")
                return

            if verify_password(password, user.password):
                set_user_session({
                    "name": user.name,
                    "email": user.email
                })
                st.success(f"Welcome back, {user.name}!")
                st.rerun()
            else:
                st.error("The password you entered is incorrect.")