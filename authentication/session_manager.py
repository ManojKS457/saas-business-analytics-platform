import streamlit as st

def initialize_session():

    if "logged_in" not in st.session_state:
        st.session_state.logged_in = False

    if "user" not in st.session_state:
        st.session_state.user = None

    if "oauth_state" not in st.session_state:
        st.session_state.oauth_state = None
    
    if "theme" not in st.session_state:
        st.session_state.theme = "system"


def set_user_session(user):

    st.session_state.logged_in = True
    st.session_state.user = user
    st.session_state.oauth_state = None


def logout():

    st.session_state.logged_in = False
    st.session_state.user = None
    st.session_state.oauth_state = None
    st.query_params.clear()

