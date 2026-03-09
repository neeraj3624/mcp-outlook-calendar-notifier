# context_server.py
from mcp.server.fastmcp import FastMCP
import os

# Create MCP server
mcp = FastMCP("User Context Server", dependencies=["python-dotenv"])

# In production, this would come from auth/session
USER_EMAIL = os.getenv("USER_EMAIL", "default@example.com")

@mcp.tool()
def get_user_info() -> str:
    """Get the current user's email address."""
    return f"Current user email: {USER_EMAIL}"

@mcp.resource("user://email")
def user_email_resource() -> str:
    """Resource providing user email."""
    return USER_EMAIL

if __name__ == "__main__":
    mcp.run(transport="stdio")