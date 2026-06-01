import os
from urllib.parse import urlencode

import streamlit as st
from authlib.integrations.requests_client import OAuth2Session
from authentication.session_manager import set_user_session
from database.db_connection import SessionLocal
from database.queries import get_user_by_email, create_user
from database.models import User

CLIENT_ID = os.getenv("GOOGLE_CLIENT_ID")
CLIENT_SECRET = os.getenv("GOOGLE_CLIENT_SECRET")
REDIRECT_URI = os.getenv("OAUTH_REDIRECT_URI")
AUTHORIZATION_URL = "https://accounts.google.com/o/oauth2/v2/auth"
TOKEN_URL = "https://oauth2.googleapis.com/token"
USER_INFO_URL = "https://openidconnect.googleapis.com/v1/userinfo"
SCOPE = "openid email profile"


def _get_query_param(name: str):
    raw = st.query_params.get(name)
    if isinstance(raw, list):
        return raw[0] if raw else None
    return raw


def google_login():

    if not CLIENT_ID or not CLIENT_SECRET or not REDIRECT_URI:
        st.warning(
            "Google OAuth is not configured. Set GOOGLE_CLIENT_ID, GOOGLE_CLIENT_SECRET, and OAUTH_REDIRECT_URI."
        )
        return

    authorization_code = _get_query_param("code")
    state = _get_query_param("state")

    if authorization_code:
        if state and st.session_state.oauth_state and state != st.session_state.oauth_state:
            st.error("OAuth state mismatch. Please try again.")
            if st.button("Retry Google Login"):
                st.session_state.oauth_state = None
                st.query_params.clear()
                st.rerun()
            return

        auth_session = OAuth2Session(
            CLIENT_ID,
            CLIENT_SECRET,
            redirect_uri=REDIRECT_URI,
            scope=SCOPE
        )

        authorization_response = f"{REDIRECT_URI}?{urlencode(st.query_params, doseq=True)}"
        try:
            auth_session.fetch_token(
                TOKEN_URL,
                authorization_response=authorization_response
            )

            user_info = auth_session.get(USER_INFO_URL).json()
            if not user_info.get("email"):
                st.error("Unable to read the Google account data.")
                return

            email = user_info["email"].lower()
            google_id = user_info.get("sub")
            name = user_info.get("name") or email.split("@")[0]

            with SessionLocal() as db:
                existing_user = get_user_by_email(db, email)
                if existing_user:
                    existing_user.google_id = google_id
                    existing_user.is_verified = True
                    db.commit()
                    user = existing_user
                else:
                    user = User(
                        name=name,
                        email=email,
                        google_id=google_id,
                        is_verified=True
                    )
                    create_user(db, user)

            set_user_session({
                "name": name,
                "email": email
            })
            st.success(f"Signed in as {name} using Google.")
            st.session_state.oauth_state = None
            st.query_params.clear()
            st.rerun()

        except Exception as exc:
            st.error(f"Google sign in failed: {exc}")
            return

        return

    auth_session = OAuth2Session(
        CLIENT_ID,
        CLIENT_SECRET,
        redirect_uri=REDIRECT_URI,
        scope=SCOPE
    )

    authorization_url, state = auth_session.create_authorization_url(
        AUTHORIZATION_URL,
        prompt="select_account"
    )
    st.session_state.oauth_state = state

    st.markdown(
        "### Continue with Google"
    )
    st.markdown(
        f"<a href=\"{authorization_url}\" class=\"google-auth-btn\">Continue with Google</a>",
        unsafe_allow_html=True
    )
