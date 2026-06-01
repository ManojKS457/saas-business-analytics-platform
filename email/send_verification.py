from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.smtp_client import SMTPClient
from email.email_templates import render_verification_email


def send_verification_email(user_email: str, verification_link: str) -> bool:
    html_content = render_verification_email(verification_link)
    
    message = MIMEMultipart("alternative")
    message["Subject"] = "Verify Your Email Address"
    message["To"] = user_email
    
    part = MIMEText(html_content, "html")
    message.attach(part)
    
    client = SMTPClient()
    success = client.send(user_email, message)
    client.disconnect()
    
    return success
