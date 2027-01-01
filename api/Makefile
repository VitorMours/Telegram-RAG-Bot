.PHONY: help dev test cov lint format migrate revision up down logs ollama-pull

APP := src.app:app
HOST := 0.0.0.0
PORT := 8000

help: ## Lista os comandos disponíveis
	@grep -E '^[a-zA-Z0-9_-]+:.*?## .*$$' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "  %-16s %s\n", $$1, $$2}'

dev: ## Sobe o FastAPI com reload via uv
	uv run uvicorn $(APP) --reload --host $(HOST) --port $(PORT)

test: ## Roda a suíte de testes
	uv run pytest -v

cov: ## Roda testes com cobertura
	uv run pytest --cov=src --cov-report=term-missing

lint: ## Checagem estática (ajuste para ruff/mypy se usar)
	uv run ruff check .

format: ## Formata o código
	uv run ruff format .

migrate: ## Aplica migrações do banco
	uv run alembic upgrade head

revision: ## Cria nova migração (ex: make revision m="add users")
	uv run alembic revision --autogenerate -m "$(m)"

up: ## Sobe infraestrutura e serviços no Docker Compose
	docker compose up -d

down: ## Derruba containers do Compose
	docker compose down

logs: ## Acompanha logs da API e do Ollama
	docker compose logs -f api ollama

ollama-pull: ## Baixa modelos no container Ollama sem travar o boot
	docker compose exec ollama ollama pull $(or $(MODEL),llama3.2)
	docker compose exec ollama ollama pull $(or $(EMBED),nomic-embed-text)