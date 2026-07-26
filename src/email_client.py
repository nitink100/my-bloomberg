"""Email client - Send digests, parse replies"""

import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import os
from dotenv import load_dotenv

load_dotenv()

class EmailClient:
    def __init__(self):
        self.smtp_server = os.getenv("SMTP_SERVER", "smtp.gmail.com")
        self.smtp_port = int(os.getenv("SMTP_PORT", "587"))
        self.sender_email = os.getenv("SENDER_EMAIL")
        self.sender_passwd = os.getenv("SENDER_PASSWORD")
    
    def send_digest(self, recipient_email: str, subject: str, body: str):
        """Send email digest."""
        try:
            msg = MIMEMultipart()
            msg["From"] = self.sender_email
            msg["To"] = recipient_email
            msg["Subject"] = subject
            msg.attach(MIMEText(body, "html"))
            
            with smtplib.SMTP(self.smtp_server, self.smtp_port) as server:
                server.starttls()
                server.login(self.sender_email, self.sender_passwd)
                server.send_message(msg)
            
            return True
        except Exception as e:
            print(f"❌ Email send failed: {e}")
            return False
    
    def parse_reply(self, email_body: str) -> dict:
        """Parse email reply for commands (e.g., 'EDIT AAPL 50')."""
        lines = email_body.split('\n')
        for line in lines:
            line = line.strip()
            if line.startswith(('EDIT', 'ADD', 'REMOVE')):
                parts = line.split()
                if len(parts) >= 2:
                    return {
                        "action": parts[0],
                        "symbol": parts[1].upper(),
                        "quantity": int(parts[2]) if len(parts) > 2 else None
                    }
        return None
