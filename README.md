# Local LLM Test API

API de testes para chat com arquitetura de provider, permitindo alternar entre:
- modo mock (sem custo)
- modo Ollama + Gemma local (sem custo por requisicao)

A troca de provedor e feita por variavel de ambiente, sem mudar endpoints.

## Arquitetura

### Visao geral

A aplicacao expoe dois endpoints HTTP:
- `GET /health`
- `POST /chat`

Fluxo principal:
1. Requisicao chega em `app/main.py`.
2. O provider ativo e criado em `app/factory.py`.
3. O contrato de entrada/saida e validado por `app/schemas.py`.
4. A resposta vem do provider selecionado:
   - `app/providers/mock.py`
   - `app/providers/ollama.py`

### Camadas

- API:
  - `app/main.py`
- Contratos (DTOs):
  - `app/schemas.py`
- Selecao de provider:
  - `app/factory.py`
- Interface base:
  - `app/providers/base.py`
- Implementacoes:
  - `app/providers/mock.py`
  - `app/providers/ollama.py`
- Testes:
  - `app/tests/test_chat.py`

### Padrao adotado

Foi usado Strategy via interface abstrata de provider:
- `app/providers/base.py` define o contrato comum.
- Providers concretos implementam o mesmo metodo `chat`.
- `app/factory.py` decide qual estrategia usar por ambiente.

Isso permite migrar para API paga depois (OpenAI, Anthropic etc.) sem quebrar o endpoint `/chat`.

## Pre-requisitos

- Python 3.10+
- pip

Para modo local com LLM:
- Ollama instalado e em execucao
- Modelo baixado (exemplo: `gemma4`)

## Como iniciar pela raiz do projeto

A raiz do projeto e:
- `/home/wellingtonog/github/domains`

### 1. Criar e ativar ambiente virtual

```bash
cd /home/wellingtonog/github/domains
python3 -m venv .venv
source .venv/bin/activate
```

### 2. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 3. Configurar provider

Use o arquivo `.env` com um dos modos abaixo.

Modo mock:

```dotenv
CHAT_PROVIDER=mock
```

Modo Ollama:

```dotenv
CHAT_PROVIDER=ollama
OLLAMA_MODEL=gemma4
OLLAMA_TEMPERATURE=0.2
```

### 4. Subir a API

```bash
uvicorn app.main:app --reload
```

A API ficara em:
- `http://127.0.0.1:8000`
- Docs interativa: `http://127.0.0.1:8000/docs`

### 5. Testar endpoint manualmente

```bash
curl -X POST "http://127.0.0.1:8000/chat" \
  -H "Content-Type: application/json" \
  -d '{"message":"Explique API em uma frase"}'
```

## Como rodar testes pela raiz

Para evitar erro de import `No module named 'app'`, rode sempre a partir da raiz:

```bash
cd /home/wellingtonog/github/domains
python -m pytest -q
```

Arquivo de testes:
- `app/tests/test_chat.py`

## Comportamento esperado dos endpoints

### GET /health

Retorna status e provider ativo, por exemplo:

```json
{"status":"ok","provider":"mock"}
```

ou

```json
{"status":"ok","provider":"ollama:gemma4"}
```

### POST /chat

Entrada:

```json
{"message":"Ola"}
```

Saida:

```json
{"provider":"mock","answer":"Resposta simulada para: Ola"}
```

## Dependencias principais

Definidas em `requirements.txt`:
- fastapi
- uvicorn
- pydantic
- pytest
- langchain
- langchain-ollama

## Troubleshooting rapido

- Erro `No module named 'app'`:
  - Rode os testes pela raiz com `python -m pytest -q`.
- Erro ao criar venv:
  - Comando correto: `python3 -m venv .venv`.
- Erro `model not found` no Ollama:
  - Verifique nome com `ollama list` e baixe com `ollama pull <modelo>`.
- API nao sobe na porta 8000:
  - Troque a porta: `uvicorn app.main:app --reload --port 8001`.

## Proxima evolucao (API paga)

1. Criar novo provider (ex.: `OpenAIProvider`) implementando a interface de `app/providers/base.py`.
2. Adicionar selecao no `app/factory.py` via variavel de ambiente.
3. Manter os mesmos contratos e endpoints em `app/main.py`, preservando compatibilidade com frontend.
