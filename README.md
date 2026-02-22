# Agent Estoque (A2A Server)

Este é um agente de Inteligência Artificial construído utilizando o **Google Agent Development Kit (ADK)** e o protocolo **Agent-to-Agent (A2A)**. O objetivo deste projeto é fornecer uma interface de gestão de estoques, categorias e catálogo de produtos integrados com a plataforma **Shopee**.

A comunicação direta com os sistemas externos para obter as ações e dados em tempo real ocorre através do protocolo **Model Context Protocol (MCP)**, cujas *tools* são providas por um servidor FastMCP localizado independentemente no backend do Ecommerce.

Estando englobado para A2A, este **Agent Estoque** pode ser acionado por outros agentes de hierarquia ou domínio diferentes para resolver as necessidades dos clientes, como um *Agent de Vendas*.

---

## 🏗️ Arquitetura do Projeto

Abaixo a estrutura do código-fonte refeita de forma clara e limpa:

```text
agent-estoque/
├── agent_estoque/             # Core Code
│   ├── __init__.py           
│   ├── config.py              # Concentra as variáveis de ambiente base (.env)
│   ├── main.py                # Server HTTP (FastAPI / a2a) que interage como backend
│   ├── agent.py               # Responsável pela instanciação do ADK Agent e prompts (instruction)
│   └── tools.py               # Encapsula o MCPToolset para integrar com o Ecommerce local
├── tests/                     # Scripts de testes A2A para interações sem interface gráfica
│   └── test_a2a_client.py     
├── Makefile                   # Target `dev` para acelerar subida de ambiente
├── pyproject.toml             # Configuração Poetry de dependências
├── .env                       # Credenciais e Links do MCP (Crie o seu a partir do .env.example)
└── README.md                  # Este arquivo central de referência
```

---

## 🚀 Como Executar Localmente

### 1. Pré-Requisitos:
- **Python 3.12+** e pacote **Poetry** instalados e configurados na máquina;
- Arquivo `.env` configurado conforme exemplo de `.env copy.example`, não se esquecendo de providenciar a `GOOGLE_API_KEY`;
- O MCP do Ecommerce **precisa** estar ligado, pois esse programa tentará carregar as ferramentas no endpoint http (usando o protocolo SSE).  
  No Ecommerce (em outra janela):  
  ```bash
  poetry run python -m src.infrastructure.mcp.server sse 8002
  ```

### 2. Instalando as Dependências:
```bash
poetry install
```

### 3. Executando o A2A Server:
Basta executar na raiz do projeto:
```bash
make dev
```
*(Também é possível levantar manualmente invocando: `poetry run uvicorn agent_estoque.main:a2a_app --host 0.0.0.0 --port 8003`)*

O servidor ficará exposto. O *Agent Card* que revela publicamente esse server aos seus companheiros estará em:
```bash
curl http://localhost:8003/.well-known/agent-card.json
```

---

## �️ Entendendo a Resposta Limitada do Agente
Houve uma modelagem de engenharia de prompt para que esse Agente tenha instruções curtas e exclusivas focadas nos parâmetros que interessam ao Agent de Venda:
1. **Nome do Produto**
2. **Breve Descrição**
3. **Link Afiliado**
4. **Link da Imagem**
5. **Preço**

Isso foi arquitetado para evitar payloads gigantes no trafego JSON-RPC do A2A, mantendo a performance da rede e do Token Limit dos próximos agentes na esteira de micro-agentes.

---

## � Ferramentas MCP Assinadas
Atualmente o servidor MCP em C++ (ou backend FastMCP no repositório de Ecommerce) suporta:
* `search_shopee_products`: Busca produtos da loja.
* `list_categories`: Lista as ramificações de catálogo locais.
* `search_shopee_categories`: Permite descobrir o token das categorias base na Shopee.
* `sync_categories`: Sincroniza o servidor local com alterações remotas da matriz Shopee.
* `get_category`: Checa informações simples de apenas 1 ID.
