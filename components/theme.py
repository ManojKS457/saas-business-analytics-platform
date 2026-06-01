import streamlit as st
from utils.constants import DARK_MODE


def apply_theme():
    """
    Apply professional dark theme to Streamlit app.
    """
    if DARK_MODE:
        st.set_page_config(
            page_title="SaaS Business Analytics",
            page_icon="📊",
            layout="wide",
            initial_sidebar_state="expanded",
            menu_items={
                "About": "SaaS Business Analytics & Prediction Platform v1.0.0"
            }
        )


def get_color_scheme() -> dict:
    """
    Returns the color scheme for the application.
    
    Returns:
        Dictionary with color variables
    """
    return {
        "primary": "#4f82ff",
        "background": "#06111f",
        "surface": "#0f1a36",
        "surface_strong": "#122145",
        "text": "#f4f8ff",
        "text_muted": "#9bb3d2",
        "border": "rgba(255, 255, 255, 0.12)",
        "success": "#4caf50",
        "warning": "#ff9800",
        "error": "#ff5c7a",
        "info": "#2196f3"
    }


def gradient_button_style(bg_color: str = "#4f82ff") -> str:
    """
    Generate CSS for gradient button styling.
    
    Args:
        bg_color: Primary button color
        
    Returns:
        CSS style string
    """
    return f"""
    background: linear-gradient(135deg, {bg_color} 0%, {adjust_brightness(bg_color, -20)} 100%);
    color: #ffffff;
    border: none;
    border-radius: 999px;
    padding: 10px 24px;
    font-weight: 600;
    cursor: pointer;
    box-shadow: 0 4px 12px rgba(79, 130, 255, 0.3);
    transition: all 0.3s ease;
    """


def adjust_brightness(color: str, percent: int) -> str:
    """
    Adjust hex color brightness.
    
    Args:
        color: Hex color code
        percent: Brightness adjustment percentage (-100 to +100)
        
    Returns:
        Adjusted hex color
    """
    color = color.lstrip('#')
    rgb = tuple(int(color[i:i+2], 16) for i in (0, 2, 4))
    
    adjusted = tuple(
        max(0, min(255, int(c * (1 + percent / 100))))
        for c in rgb
    )
    
    return '#{:02x}{:02x}{:02x}'.format(*adjusted)


def container_style(style_type: str = "card") -> str:
    """
    Get container styling based on type.
    
    Args:
        style_type: 'card', 'panel', or 'alert'
        
    Returns:
        CSS style string
    """
    styles = {
        "card": "background: #0f1a36; border: 1px solid rgba(255,255,255,0.12); border-radius: 16px; padding: 20px;",
        "panel": "background: #122145; border: 1px solid rgba(255,255,255,0.08); border-radius: 12px; padding: 16px;",
        "alert": "background: rgba(255,92,122,0.1); border: 1px solid rgba(255,92,122,0.3); border-radius: 8px; padding: 12px;"
    }
    return styles.get(style_type, styles["card"])
