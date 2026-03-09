# mcp_outlook_client/main.py
import asyncio
import os
import logging
from dotenv import load_dotenv
from .outlook_handler import OutlookHandler
from .email_notifier import EmailNotifier
from .client import MCPClient

load_dotenv()
logger = logging.getLogger(__name__)

class ScheduleNotifierApp:
    """Main application to fetch schedule and send notifications."""
    
    def __init__(self):
        # Configure paths
        self.outlook_server_path = os.getenv(
            'OUTLOOK_SERVER_PATH',
            '/path/to/mcp-outlook-server/dist/index.js'
        )
        self.user_context_server = os.getenv(
            'USER_CONTEXT_SERVER',
            '/path/to/user-context-server'
        )
        
        # SMTP configuration for notifications
        self.smtp_config = {
            'host': os.getenv('SMTP_HOST', 'smtp.gmail.com'),
            'port': int(os.getenv('SMTP_PORT', '587')),
            'username': os.getenv('SMTP_USERNAME'),
            'password': os.getenv('SMTP_PASSWORD'),
            'use_tls': os.getenv('SMTP_USE_TLS', 'true').lower() == 'true'
        }
        
        self.outlook = OutlookHandler(self.outlook_server_path)
        self.notifier = EmailNotifier(self.smtp_config)
    
    async def get_user_email_from_context(self) -> str:
        """Fetch user email from the context MCP server."""
        # This assumes you have a context server that provides user info
        # You'll need to implement this based on your context server
        async with MCPClient("python", ["-m", self.user_context_server]) as client:
            tools = await client.list_tools()
            # Look for a tool that returns user email
            result = await client.call_tool("get_user_info", {})
            # Parse based on your server's response format
            return result.content[0].text
    
    async def run(self):
        """Main execution flow."""
        try:
            # Step 1: Get user email from context
            logger.info("Fetching user email from context...")
            user_email = await self.get_user_email_from_context()
            logger.info(f"User email: {user_email}")
            
            # Step 2: Authenticate with Outlook (first time only)
            await self.outlook.authenticate()
            
            # Step 3: Fetch upcoming events
            logger.info("Fetching upcoming calendar events...")
            events = await self.outlook.get_upcoming_events(days_ahead=7)
            
            # Step 4: Format schedule summary
            summary = self.notifier.format_schedule_summary(events)
            
            # Step 5: Send email notification
            subject = "📅 Your Weekly Schedule Summary"
            self.notifier.send_email(user_email, subject, summary)
            
            logger.info("Process completed successfully")
            
        except Exception as e:
            logger.error(f"Process failed: {e}", exc_info=True)
            raise

async def main():
    app = ScheduleNotifierApp()
    await app.run()

if __name__ == "__main__":
    asyncio.run(main())