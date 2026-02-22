.PHONY: dev

dev:
	poetry run uvicorn agent_estoque.main:a2a_app --host 0.0.0.0 --port 8003
