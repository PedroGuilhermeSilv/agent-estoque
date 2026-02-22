from google.adk.tools.mcp_tool import McpToolset
from google.adk.tools.mcp_tool.mcp_session_manager import SseConnectionParams

from .config import MCP_SERVER_URL

# ==================== MCP TOOLSET ====================

# Conecta ao MCP Server via HTTP stream (SSE).
# O McpToolset descobre automaticamente as tools do MCP Server,
# converte para tools ADK, e faz proxy das chamadas.
mcp_tools = McpToolset(
    connection_params=SseConnectionParams(
        url=MCP_SERVER_URL,
    ),
)
