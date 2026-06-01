import smtplib
import os
from typing import Optional


class SMTPClient:
    def __init__(self):
        self.smtp_server = os.getenv("SMTP_SERVER", "smtp.gmail.com")
        self.smtp_port = int(os.getenv("SMTP_PORT", 587))
        self.sender_email = os.getenv("SMTP_EMAIL")
        self.sender_password = os.getenv("SMTP_PASSWORD")
        self.connection = None
    
    def connect(self) -> bool:
        try:
            self.connection = smtplib.SMTP(self.smtp_server, self.smtp_port)
            self.connection.starttls()
            self.connection.login(self.sender_email, self.sender_password)
            return True
        except Exception as e:
            print(f"SMTP connection failed: {e}")
            return False
    
    def disconnect(self):
        if self.connection:
            self.connection.quit()
    
    def send(self, recipient: str, message):
        if not self.connection:
            if not self.connect():
                return False
        
        try:
            self.connection.sendmail(self.sender_email, recipient, message.as_string())
            return True
        except Exception as e:
            print(f"Send failed: {e}")
            return False
