# mcp_outlook_client/outlook_handler.py
from datetime import datetime, timedelta
from typing import Dict, Any, List
import logging
from .client import MCPClient

logger = logging.getLogger(__name__)

class OutlookHandler:
    """Handles Outlook calendar operations via MCP."""
    
    def __init__(self, outlook_server_path: str):
        self.outlook_server_path = outlook_server_path
        self.client = None
    
    async def authenticate(self):
        """Start authentication flow."""
        # This would interact with the auth server
        logger.info("Please complete authentication at http://localhost:3333/auth")
        # In production, you'd wait for auth completion
        await asyncio.sleep(5)
    
    async def get_upcoming_events(self, days_ahead: int = 7) -> List[Dict[str, Any]]:
        """Fetch upcoming calendar events."""
        async with MCPClient("node", [self.outlook_server_path]) as client:
            # Get current time and end time
            start_time = datetime.now().isoformat()
            end_time = (datetime.now() + timedelta(days=days_ahead)).isoformat()
            
            # Call the Outlook calendar list tool
            result = await client.call_tool("outlook_calendar_events_list", {
                "startDateTime": start_time,
                "endDateTime": end_time
            })
            
            return result.content
    
    async def get_user_email(self) -> str:
        """Get the authenticated user's email."""
        async with MCPClient("node", [self.outlook_server_path]) as client:
            # This assumes there's a tool to get user info
            # You might need to implement this or fetch from context
            result = await client.call_tool("outlook_user_info", {})
            return result.content[0].text