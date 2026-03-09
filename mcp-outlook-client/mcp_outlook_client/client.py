# mcp_outlook_client/client.py
import asyncio
import logging
from contextlib import AsyncExitStack
from typing import Optional, Dict, Any
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class MCPClient:
    """Base MCP client for connecting to MCP servers."""
    
    def __init__(self, server_command: str, server_args: list = None):
        self.server_command = server_command
        self.server_args = server_args or []
        self.session: Optional[ClientSession] = None
        self.exit_stack = AsyncExitStack()
    
    async def __aenter__(self):
        """Connect to the MCP server."""
        server_params = StdioServerParameters(
            command=self.server_command,
            args=self.server_args
        )
        
        stdio_transport = await self.exit_stack.enter_async_context(
            stdio_client(server_params)
        )
        read, write = stdio_transport
        self.session = await self.exit_stack.enter_async_context(
            ClientSession(read, write)
        )
        
        await self.session.initialize()
        logger.info("Connected to MCP server")
        return self
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        await self.exit_stack.aclose()
    
    async def list_tools(self):
        """List available tools from the server."""
        tools = await self.session.list_tools()
        return tools.tools
    
    async def call_tool(self, tool_name: str, arguments: Dict[str, Any]):
        """Call a specific tool on the server."""
        result = await self.session.call_tool(tool_name, arguments)
        return result