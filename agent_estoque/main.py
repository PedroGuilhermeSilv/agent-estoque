"""
Agente de Estoque — ADK Agent exposto via protocolo A2A.

Este agente gerencia operações de estoque e produtos, com integração
à Shopee. As tools vêm do MCP Server (no repositório de Ecommerce) via HTTP stream.

O agente funciona como um A2A Server para que outros agentes
(como o agent-venda) possam se comunicar com ele via protocolo A2A.

Uso:
    # 1. Primeiro, inicie o MCP Server do seu Ecommerce local:
    poetry run python -m src.infrastructure.mcp.server sse 8002

    # 2. Depois, inicie o A2A Server neste projeto:
    make dev
    # (ou: poetry run uvicorn agent_estoque.main:a2a_app --host 0.0.0.0 --port 8003)

    # 3. Verificar Agent Card:
    curl http://localhost:8003/.well-known/agent-card.json
"""

from google.adk.a2a.utils.agent_to_a2a import to_a2a

from .config import A2A_PORT
from .agent import root_agent

# ==================== EXPOSIÇÃO VIA A2A ====================

# Converte o agente ADK em uma aplicação A2A Server.
# Isso automaticamente:
# 1. Gera um Agent Card com as skills do agente
# 2. Expõe o endpoint /.well-known/agent-card.json
# 3. Implementa SendMessage e SendStreamingMessage do protocolo A2A
# 4. Gerencia Tasks, Messages, Artifacts conforme a especificação A2A
a2a_app = to_a2a(root_agent, port=A2A_PORT)
