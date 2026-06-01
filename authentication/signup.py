import streamlit as st
from authentication.session_manager import set_user_session
from database.db_connection import SessionLocal
from database.queries import get_user_by_email, create_user
from database.models import User
from services.auth_service import hash_password
from utils.helpers import load_html

def signup_page():

    st.markdown(load_html("assets/templates/signup.html"), unsafe_allow_html=True)
    st.markdown("## Create Account")
    st.markdown("Sign up with your name, email, and password, or use Google to register instantly.")

    name = st.text_input("Full Name")
    email = st.text_input("Email")
    password = st.text_input(
        "Password",
        type="password"
    )

    if st.button("Create Account"):
        if not name or not email or not password:
            st.error("Please complete all fields to create an account.")
            return

        with SessionLocal() as db:
            existing_user = get_user_by_email(db, email.lower())
            if existing_user:
                st.error("An account already exists with that email.")
                return

            user = User(
                name=name,
                email=email.lower(),
                password=hash_password(password),
                is_verified=False
            )
            create_user(db, user)

        set_user_session({
            "name": user.name,
            "email": user.email
        })
        st.success("Your account has been created successfully!")
        st.rerun()
