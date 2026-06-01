from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.smtp_client import SMTPClient
from email.email_templates import render_churn_alert_email


def send_churn_alert(user_email: str) -> bool:
    html_content = render_churn_alert_email()
    
    message = MIMEMultipart("alternative")
    message["Subject"] = "Churn Rate Alert - Immediate Action Required"
    message["To"] = user_email
    
    part = MIMEText(html_content, "html")
    message.attach(part)
    
    client = SMTPClient()
    success = client.send(user_email, message)
    client.disconnect()
    
    return success
