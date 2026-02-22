import asyncio
from google.adk.agents.remote_a2a_agent import RemoteA2aAgent
from google.adk.runners import Runner
from google.adk.sessions.in_memory_session_service import InMemorySessionService
from google.genai import types


async def main():
    print("Conectando ao Agent Estoque (A2A Server) na porta 8003...")

    agent_estoque_remoto = RemoteA2aAgent(
        name="agent_estoque_client",
        description="Cliente de teste para o Agente de Estoque",
        agent_card="http://localhost:8003/.well-known/agent-card.json",
    )

    runner = Runner(
        app_name="teste_app",
        agent=agent_estoque_remoto,
        session_service=InMemorySessionService(),
        auto_create_session=True,
    )

    pergunta = "Você tem luvas de academia disponíveis em estoque na Shopee?"
    print(f"\nEnviando pergunta: '{pergunta}'")

    try:
        new_msg = types.Content(parts=[types.Part.from_text(text=pergunta)])

        async for event in runner.run_async(
            user_id="user_123", session_id="session_123", new_message=new_msg
        ):
            if event.get_text():
                print(event.get_text())
            elif event.error_message:
                print(f"[ERRO DO AGENTE]: {event.error_message}")

    except Exception as e:
        print(f"\nErro ao se comunicar com o agente: {e}")


if __name__ == "__main__":
    asyncio.run(main())
