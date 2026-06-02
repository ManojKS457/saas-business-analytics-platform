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


def get_theme_css(theme: str) -> str:
    """
    Get CSS based on selected theme.
    
    Args:
        theme: 'light', 'dark', or 'system'
        
    Returns:
        CSS string with theme colors
    """
    if theme == "light":
        return """
        <style>
        /* Force light theme on all elements */
        html, body, .stApp, .appview-container, .main, [data-testid="stAppViewContainer"],
        [data-testid="stHeader"], [data-testid="stVerticalBlock"],
        [data-testid="stVerticalBlockBorderWrapper"], .stMainBlockContainer,
        section.main, .css-1d391kg, .css-1v0mbdj, .css-18e3th9 {
            background-color: #f8f9fa !important;
            background: #f8f9fa !important;
            color: #1a1a1a !important;
        }
        
        .element-container, .stButton, .stTextInput, .stNumberInput,
        .stSelectbox, .stCheckbox, .stRadio, .stMultiSelect,
        .stColorPicker, .stDateInput, .stTimeInput, .stTextArea {
            background-color: #f8f9fa !important;
        }
        
        /* Text colors */
        h1, h2, h3, h4, h5, h6, p, span, label, div, li, td, th {
            color: #1a1a1a !important;
        }
        
        /* Input fields */
        input, textarea, select {
            background-color: #ffffff !important;
            color: #1a1a1a !important;
            border-color: rgba(0, 0, 0, 0.1) !important;
        }
        
        /* Selectbox styling for light mode */
        .stSelectbox, [role="combobox"], [role="listbox"] {
            background-color: #ffffff !important;
            color: #000000 !important;
        }
        
        .stSelectbox > div, .stSelectbox div, [role="combobox"] span, [role="listbox"] span {
            color: #000000 !important;
            background-color: #ffffff !important;
        }
        
        [role="option"], [role="option"] span, [role="option"] p {
            color: #000000 !important;
            background-color: #ffffff !important;
        }
        
        /* Selectbox button and dropdown container */
        button[aria-label*="select"], button[aria-label*="Select"],
        .streamlit-selectbox button, [data-testid="selectbox"] button,
        div.streamlit-select button {
            background-color: #ffffff !important;
            color: #000000 !important;
            border-color: rgba(0, 0, 0, 0.1) !important;
        }
        
        button[aria-label*="select"] span, button[aria-label*="Select"] span,
        .streamlit-selectbox button span, [data-testid="selectbox"] button span,
        button[aria-label*="select"] p, button[aria-label*="Select"] p,
        .streamlit-selectbox button p, [data-testid="selectbox"] button p {
            color: #000000 !important;
        }
        
        /* Force text color on all selectbox text elements */
        .stSelectbox * {
            color: #000000 !important;
        }
        
        /* Dropdown menu items */
        [data-testid="selectbox-option"], .selectbox-option, 
        [role="option"] {
            background-color: #ffffff !important;
            color: #000000 !important;
            border-color: rgba(0, 0, 0, 0.05) !important;
        }
        
        [role="option"]:hover, [role="option"]:focus {
            background-color: #f0f2f5 !important;
            color: #000000 !important;
        }
        
        [role="option"][aria-selected="true"] {
            background-color: #e8eaed !important;
            color: #000000 !important;
        }
        
        /* Streamlit components */
        .stTabs, .stExpander, .stSelectbox, .stMultiSelect, .stDateInput, .stTimeInput,
        .stCheckbox, .stRadio, .stColorPicker, .stSlider, .stNumberInput, .stTextInput,
        .stTextArea, .stFileUploader {
            background-color: #f8f9fa !important;
        }
        
        .stFileUploader > div {
            background-color: #ffffff !important;
            border-color: rgba(0, 0, 0, 0.1) !important;
        }
        
        /* Metrics and cards */
        .stMetric, .stMetricDelta, .metric-card, .streamlit-expanderContent,
        .stTabs [role="tabpanel"], div[role="region"] {
            background-color: #ffffff !important;
            color: #1a1a1a !important;
        }
        
        /* Custom cards */
        div[style*="#0f1a36"], div[style*="background: linear-gradient(135deg, rgba(79, 130, 255"] {
            background-color: #ffffff !important;
            border-color: rgba(0, 0, 0, 0.08) !important;
        }
        
        div[style*="#9bb3d2"], div[style*="#b1c0e0"], div[style*="#7a8bb3"] {
            color: #5f6368 !important;
        }
        
        /* Charts and plots */
        .plotly-graph-div, .stPlotlyChart {
            background-color: #f8f9fa !important;
        }
        
        .modebar, .modebar-group, .modebar-btn {
            background-color: #ffffff !important;
            border-color: rgba(0, 0, 0, 0.08) !important;
            color: #1a1a1a !important;
        }
        
        .modebar-btn:hover {
            background-color: #f0f2f5 !important;
        }
        
        /* DataFrames */
        .stDataFrame {
            background-color: #ffffff !important;
            border-color: rgba(0, 0, 0, 0.08) !important;
        }
        
        /* Sidebar */
        [data-testid="stSidebar"] {
            background-color: #f8f9fa !important;
        }
        
        /* Ensure overrides */
        [style*="background"], [style*="background-color"] {
            background-color: inherit !important;
        }
        </style>
        """
    
    elif theme == "dark":
        return """
        <style>
        /* Force dark theme on all elements */
        html, body, .stApp, .appview-container, .main, [data-testid="stAppViewContainer"],
        [data-testid="stHeader"], [data-testid="stVerticalBlock"],
        [data-testid="stVerticalBlockBorderWrapper"], .stMainBlockContainer,
        section.main, .css-1d391kg, .css-1v0mbdj, .css-18e3th9 {
            background-color: #06111f !important;
            background: #06111f !important;
            color: #f4f8ff !important;
        }
        
        .element-container, .stButton, .stTextInput, .stNumberInput,
        .stSelectbox, .stCheckbox, .stRadio, .stMultiSelect,
        .stColorPicker, .stDateInput, .stTimeInput, .stTextArea {
            background-color: #06111f !important;
        }
        
        /* Text colors */
        h1, h2, h3, h4, h5, h6, p, span, label, div, li, td, th {
            color: #f4f8ff !important;
        }
        
        /* Input fields */
        input, textarea, select {
            background-color: #0f1a36 !important;
            color: #f4f8ff !important;
            border-color: rgba(255, 255, 255, 0.12) !important;
        }
        
        /* Select/Dropdown styling */
        select, [role="combobox"], [role="listbox"], .streamlit-select {
            background-color: #0f1a36 !important;
            color: #f4f8ff !important;
            border-color: rgba(255, 255, 255, 0.12) !important;
        }
        
        select option {
            background-color: #0f1a36 !important;
            color: #f4f8ff !important;
        }
        
        /* Streamlit components */
        .stTabs, .stExpander, .stSelectbox, .stMultiSelect, .stDateInput, .stTimeInput,
        .stCheckbox, .stRadio, .stColorPicker, .stSlider, .stNumberInput, .stTextInput,
        .stTextArea, .stFileUploader {
            background-color: #06111f !important;
        }
        
        .stFileUploader > div {
            background-color: #0f1a36 !important;
            border-color: rgba(255, 255, 255, 0.12) !important;
        }
        
        /* Metrics and cards */
        .stMetric, .stMetricDelta, .metric-card, .streamlit-expanderContent,
        .stTabs [role="tabpanel"], div[role="region"] {
            background-color: #0f1a36 !important;
            color: #f4f8ff !important;
        }
        
        /* Charts and plots */
        .plotly-graph-div, .stPlotlyChart {
            background-color: #06111f !important;
        }
        
        .modebar, .modebar-group, .modebar-btn {
            background-color: rgba(8, 18, 35, 0.95) !important;
            border-color: rgba(255, 255, 255, 0.12) !important;
            color: #ffffff !important;
        }
        
        .modebar-btn:hover {
            background-color: rgba(79, 130, 255, 0.24) !important;
        }
        
        /* DataFrames */
        .stDataFrame {
            background-color: #0f1a36 !important;
            border-color: rgba(255, 255, 255, 0.08) !important;
        }
        
        /* Sidebar */
        [data-testid="stSidebar"] {
            background-color: #06111f !important;
        }
        
        /* streamlit-option-menu styling */
        .nav-link-selected {
            background-color: #ff5757 !important;
            color: #ffffff !important;
            border-radius: 0.5rem !important;
        }
        
        .nav-link {
            color: #f4f8ff !important;
            background-color: #06111f !important;
        }
        
        .nav-link:hover {
            background-color: #0f1a36 !important;
            color: #4f82ff !important;
        }
        
        .option-menu-container {
            background-color: #06111f !important;
        }
        
        .option-menu-container > div {
            background-color: #06111f !important;
        }
        
        /* Menu title styling */
        .option-menu-title {
            color: #f4f8ff !important;
        }
        
        /* Dropdown and select menus */
        .dropdown-content, .streamlit-selectbox, [role="option"],
        .streamlit-expander-header, .streamlit-radio-group {
            background-color: #0f1a36 !important;
            color: #f4f8ff !important;
            border-color: rgba(255, 255, 255, 0.12) !important;
        }
        
        /* Ensure all form elements are dark */
        .stSelectbox > div, .stSelectbox > label, 
        .stTextInput > div, .stTextInput > label,
        .stNumberInput > div, .stNumberInput > label {
            color: #f4f8ff !important;
        }
        
        /* Text in selectbox/dropdowns */
        .streamlit-select-item, [role="option"] span, [role="option"] p {
            color: #f4f8ff !important;
        }
        
        /* Ensure overrides */
        [style*="background"], [style*="background-color"] {
            background-color: inherit !important;
        }
        </style>
        """
    
    else:  # system
        return ""


def apply_theme_switcher():
    """
    Initialize theme in session state if not already set.
    """
    if "theme" not in st.session_state:
        st.session_state.theme = "dark"


def render_theme_selector():
    """
    Render theme selection buttons and apply selected theme CSS.
    """
    st.markdown("### Theme")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("🖥️ System", key="theme_system", use_container_width=True):
            st.session_state.theme = "system"
            st.rerun()
    
    with col2:
        if st.button("☀️ Light", key="theme_light", use_container_width=True):
            st.session_state.theme = "light"
            st.rerun()
    
    with col3:
        if st.button("🌙 Dark", key="theme_dark", use_container_width=True):
            st.session_state.theme = "dark"
            st.rerun()
    
    # Show current theme
    theme_emoji = {"light": "☀️", "dark": "🌙", "system": "🖥️"}
    st.caption(f"Current: {theme_emoji.get(st.session_state.theme, '🖥️')} {st.session_state.theme.title()}")

