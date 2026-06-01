from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
from email.smtp_client import SMTPClient
from email.email_templates import render_weekly_report_email
from pathlib import Path


def send_weekly_report(user_email: str, report_file_path: str = None) -> bool:
    html_content = render_weekly_report_email(report_file_path or "")
    
    message = MIMEMultipart("alternative")
    message["Subject"] = "Weekly SaaS Analytics Report"
    message["To"] = user_email
    
    part = MIMEText(html_content, "html")
    message.attach(part)
    
    if report_file_path and Path(report_file_path).exists():
        with open(report_file_path, "rb") as attachment:
            part_attachment = MIMEBase("application", "octet-stream")
            part_attachment.set_payload(attachment.read())
            encoders.encode_base64(part_attachment)
            part_attachment.add_header("Content-Disposition", f"attachment; filename= {Path(report_file_path).name}")
            message.attach(part_attachment)
    
    client = SMTPClient()
    success = client.send(user_email, message)
    client.disconnect()
    
    return success
