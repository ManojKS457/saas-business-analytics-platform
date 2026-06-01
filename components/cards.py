import streamlit as st


def metric_card(label: str, value: str, subtitle: str = None):
    """
    Display a professional metric card with label, value, and optional subtitle.
    
    Args:
        label: Card title
        value: Main metric value to display
        subtitle: Optional smaller text below value
    """
    card_html = f"""
    <div style="
        background: linear-gradient(135deg, rgba(79, 130, 255, 0.1) 0%, rgba(58, 95, 214, 0.05) 100%);
        border: 1px solid rgba(79, 130, 255, 0.2);
        border-radius: 16px;
        padding: 20px;
        margin: 10px 0;
        text-align: center;
        box-shadow: 0 8px 16px rgba(0, 0, 0, 0.2);
    ">
        <p style="color: #9bb3d2; font-size: 14px; margin: 0 0 8px 0; font-weight: 500;">{label}</p>
        <h2 style="color: #ffffff; font-size: 32px; margin: 0; font-weight: 700;">{value}</h2>
        {f'<p style="color: #7a8bb3; font-size: 12px; margin: 8px 0 0 0;">{subtitle}</p>' if subtitle else ''}
    </div>
    """
    st.markdown(card_html, unsafe_allow_html=True)


def summary_card(title: str, content: str, icon: str = "📊"):
    """
    Display a summary card with title, icon, and content.
    
    Args:
        title: Card heading
        content: Card body text
        icon: Emoji icon to display
    """
    card_html = f"""
    <div style="
        background: #0f1a36;
        border: 1px solid rgba(255, 255, 255, 0.12);
        border-radius: 18px;
        padding: 24px;
        margin: 16px 0;
    ">
        <div style="display: flex; align-items: center; gap: 12px; margin-bottom: 12px;">
            <span style="font-size: 24px;">{icon}</span>
            <h3 style="color: #ffffff; margin: 0; font-size: 18px;">{title}</h3>
        </div>
        <p style="color: #b1c0e0; line-height: 1.6; margin: 0;">{content}</p>
    </div>
    """
    st.markdown(card_html, unsafe_allow_html=True)


def alert_card(message: str, alert_type: str = "info"):
    """
    Display an alert/notification card.
    
    Args:
        message: Alert message text
        alert_type: 'info', 'warning', or 'error'
    """
    colors = {
        "info": {"bg": "rgba(79, 130, 255, 0.1)", "border": "rgba(79, 130, 255, 0.3)", "text": "#4f82ff", "icon": "ℹ️"},
        "warning": {"bg": "rgba(255, 152, 0, 0.1)", "border": "rgba(255, 152, 0, 0.3)", "text": "#ff9800", "icon": "⚠️"},
        "error": {"bg": "rgba(255, 92, 122, 0.1)", "border": "rgba(255, 92, 122, 0.3)", "text": "#ff5c7a", "icon": "❌"}
    }
    style = colors.get(alert_type, colors["info"])
    
    card_html = f"""
    <div style="
        background: {style['bg']};
        border: 1px solid {style['border']};
        border-radius: 12px;
        padding: 16px;
        margin: 12px 0;
        display: flex;
        gap: 12px;
        align-items: flex-start;
    ">
        <span style="font-size: 20px; flex-shrink: 0;">{style['icon']}</span>
        <p style="color: {style['text']}; margin: 0; line-height: 1.5;">{message}</p>
    </div>
    """
    st.markdown(card_html, unsafe_allow_html=True)
