from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.smtp_client import SMTPClient
from email.email_templates import render_reset_password_email


def send_reset_password_email(user_email: str, reset_link: str) -> bool:
    html_content = render_reset_password_email(reset_link)
    
    message = MIMEMultipart("alternative")
    message["Subject"] = "Reset Your Password"
    message["To"] = user_email
    
    part = MIMEText(html_content, "html")
    message.attach(part)
    
    client = SMTPClient()
    success = client.send(user_email, message)
    client.disconnect()
    
    return success
