from pathlib import Path
import streamlit as st


def local_css(file_name: str):
    css_path = Path(file_name)
    if css_path.exists():
        st.markdown(f"<style>{css_path.read_text(encoding='utf-8')}</style>", unsafe_allow_html=True)


def load_html(file_name: str) -> str:
    html_path = Path(file_name)
    if html_path.exists():
        return html_path.read_text(encoding='utf-8')
    return ""
