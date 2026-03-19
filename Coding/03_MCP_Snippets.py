# MCP – Interview-Ready Code Snippets

# --- Create MCP server (FastMCP) ---
from mcp.server.fastmcp import FastMCP  # or: from fastmcp import FastMCP
mcp = FastMCP("my-server")

@mcp.tool()
def get_weather(city: str) -> str:
    """Get weather for a city."""
    return f"Weather in {city}: 72F"
mcp.run()  # stdio or streamable-http

# --- Use MCP tools in LangGraph ---
# pip install langchain-mcp-adapters
from langchain_mcp_adapters import load_mcp_tools
tools = load_mcp_tools("http://localhost:8080/mcp")
builder.add_node("tools", ToolNode(tools))
