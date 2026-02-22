import os
from dotenv import load_dotenv

load_dotenv()

# ==================== CONFIGURAÇÃO ====================

# URL do MCP Server rodando em HTTP (SSE transport)
MCP_SERVER_URL = os.getenv("MCP_SERVER_URL", "http://localhost:8002/sse")

# Porta do A2A Server
A2A_PORT = int(os.getenv("A2A_PORT", "8003"))
