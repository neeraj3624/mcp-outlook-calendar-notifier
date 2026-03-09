# mcp_outlook_client/email_notifier.py
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from typing import List, Dict, Any
import logging

logger = logging.getLogger(__name__)

class EmailNotifier:
    """Sends email notifications via SMTP."""
    
    def __init__(self, smtp_config: dict):
        """
        smtp_config should contain:
        - host: SMTP server host
        - port: SMTP server port
        - username: SMTP username
        - password: SMTP password
        - use_tls: whether to use TLS
        """
        self.config = smtp_config
    
    def format_schedule_summary(self, events: List[Dict[str, Any]]) -> str:
        """Format events into a readable schedule summary."""
        if not events:
            return "No upcoming events in the next 7 days."
        
        summary = "📅 Your Upcoming Schedule\n"
        summary += "=" * 40 + "\n\n"
        
        for event in events:
            # Parse event data (adjust based on actual response format)
            subject = event.get('subject', 'Untitled')
            start = event.get('start', {}).get('dateTime', 'Unknown')
            end = event.get('end', {}).get('dateTime', 'Unknown')
            location = event.get('location', {}).get('displayName', 'No location')
            
            summary += f"📌 {subject}\n"
            summary += f"   📍 {location}\n"
            summary += f"   🕒 {start} → {end}\n\n"
        
        return summary
    
    def send_email(self, to_email: str, subject: str, body: str):
        """Send email via SMTP."""
        msg = MIMEMultipart()
        msg['From'] = self.config['username']
        msg['To'] = to_email
        msg['Subject'] = subject
        
        msg.attach(MIMEText(body, 'plain'))
        
        try:
            server = smtplib.SMTP(self.config['host'], self.config['port'])
            if self.config.get('use_tls', True):
                server.starttls()
            server.login(self.config['username'], self.config['password'])
            server.send_message(msg)
            server.quit()
            logger.info(f"Email sent successfully to {to_email}")
        except Exception as e:
            logger.error(f"Failed to send email: {e}")
            raise