# API com Docker Compose e Ollama local

O Compose inicia somente a API. O Ollama e o modelo Qwen continuam rodando no
computador; a API no container se conecta a eles pela porta `11434`.

## Pré-requisitos

- Docker com Docker Compose.
- Ollama instalado e em execução no computador.
- O modelo definido em `api/.env` disponível no Ollama. Confira com
  `ollama list`; se necessário, baixe-o com `ollama pull qwen3.5:4b`.
- O arquivo `api/.env` preenchido. O Compose o carrega em tempo de execução,
  sem copiá-lo para a imagem. `OLLAMA_MODEL` deve corresponder ao modelo
  instalado; o valor de `OLLAMA_URL` é substituído no container pelo endereço
  do Ollama no computador.

O Ollama precisa aceitar conexões fora do endereço local `127.0.0.1`. No Linux,
se ele ainda não estiver rodando como serviço, inicie-o com:

```bash
OLLAMA_HOST=0.0.0.0:11434 ollama serve
```

Se o Ollama já estiver rodando como serviço ou aplicativo, configure
`OLLAMA_HOST=0.0.0.0:11434` no ambiente desse serviço/aplicativo e reinicie-o.

## Iniciar

Na pasta `api`:

```bash
docker compose -f Docker/compose.yaml up --build
```

A documentação da API fica em <http://localhost:8000/docs>. Para encerrar:

```bash
docker compose -f Docker/compose.yaml down
```
