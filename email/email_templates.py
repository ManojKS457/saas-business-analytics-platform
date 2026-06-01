from pathlib import Path


def load_template(template_name: str) -> str:
    template_path = Path(f"assets/email_templates/{template_name}.html")
    if template_path.exists():
        return template_path.read_text(encoding="utf-8")
    return ""


def render_welcome_email(user_name: str) -> str:
    template = load_template("welcome")
    return template.replace("{{USER_NAME}}", user_name)


def render_churn_alert_email() -> str:
    return load_template("churn_alert")


def render_verification_email(verification_link: str) -> str:
    template = load_template("verification")
    return template.replace("{{VERIFICATION_LINK}}", verification_link)


def render_reset_password_email(reset_link: str) -> str:
    template = load_template("reset_password")
    return template.replace("{{RESET_LINK}}", reset_link)


def render_weekly_report_email(report_url: str) -> str:
    template = load_template("weekly_report")
    return template.replace("{{REPORT_URL}}", report_url)
