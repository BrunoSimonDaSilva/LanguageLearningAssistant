# Language Learning Assistant

Projeto de estudo sobre o uso de Large Language Models (LLMs) em plataformas de ensino de idiomas. A aplicação permite que uma pessoa escreva trechos em inglês ou japonês e receba uma análise de gramática, correções, explicações, exemplos e sugestões de prática.

## O que foi estudado

- Integração de uma interface React com um backend Python via API REST.
- Uso de LLM para correção pedagógica de texto em inglês e japonês.
- Engenharia de prompt para manter respostas didáticas, estruturadas e no idioma escolhido pelo estudante.
- Separação entre instruções de sistema e conteúdo fornecido pelo usuário para reduzir prompt injection.
- Validação de entrada na API com Pydantic.
- Comunicação segura entre frontend e backend por CORS e autenticação opcional com bearer token.
- Configuração de provedores externos por variáveis de ambiente, sem armazenar segredos no código.
- Boas práticas de falha: não expor detalhes internos de provedores ao cliente e configurar respostas HTTP adequadas.
- Organização em frontend SPA e backend independente, facilitando implantação e testes separadamente.

## Arquitetura

- `LanguageAssistant-frontend`: aplicação React/Vite com seleção de idioma e chat de estudo.
- `LanguageAssistant-backend`: API FastAPI que valida mensagens e chama o modelo por LiteLLM/LlamaIndex.
- Groq: provedor usado para servir o modelo `llama-3.3-70b-versatile` por padrão.

## Como iniciar

### Pré-requisitos

- Python 3.11 ou superior
- Node.js 20 ou superior
- Uma chave da API Groq

### 1. Configurar o backend

```powershell
cd LanguageAssistant-backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Edite `.env` e defina `GROQ_API_KEY`. A chave nunca deve ser enviada ao frontend ou versionada.

Opcionalmente, configure `API_AUTH_TOKEN` com um token forte. Se configurado, o backend exigirá `Authorization: Bearer <token>` no endpoint `/chat`.

Inicie o servidor:

```powershell
python -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

API disponível em `http://127.0.0.1:8000`. Documentação interativa em `http://127.0.0.1:8000/docs`.

### 2. Configurar o frontend

Em outro terminal:

```powershell
cd LanguageAssistant-frontend
Copy-Item .env.example .env
npm install
npm run dev
```

A interface estará normalmente em `http://localhost:5173`. Edite `.env` se o backend estiver em outro endereço. Quando o backend usa `API_AUTH_TOKEN`, o mesmo valor deve ser informado em `VITE_API_AUTH_TOKEN`.

## Variáveis de ambiente

### Backend

| Variável | Obrigatória | Descrição |
|---|---|---|
| `GROQ_API_KEY` | Sim | Credencial usada pelo provedor Groq |
| `API_AUTH_TOKEN` | Não | Protege `/chat` com bearer token |
| `CORS_ALLOWED_ORIGINS` | Não | Origens separadas por vírgula; padrão: `http://localhost:5173` |
| `LLM_MODEL` | Não | Modelo LiteLLM; padrão: `groq/llama-3.3-70b-versatile` |

### Frontend

| Variável | Obrigatória | Descrição |
|---|---|---|
| `VITE_API_URL` | Não | URL pública do backend; padrão: `http://localhost:8000` |
| `VITE_API_AUTH_TOKEN` | Condicional | Mesmo token configurado em `API_AUTH_TOKEN` |

## Comandos de validação

Backend:

```powershell
cd LanguageAssistant-backend
python -m compileall app
python -c "from app.main import app; print(app.title)"
```

Frontend:

```powershell
cd LanguageAssistant-frontend
npm run lint
npm run build
```

## Limitações e decisões de estudo

- O projeto não implementa contas de usuário ou banco de dados; o token opcional é uma proteção simples, não um sistema completo de identidade.
- As respostas são geradas por modelo externo e podem conter erros; elas não substituem avaliação humana profissional.
- Texto enviado ao modelo não é armazenado pelo código deste projeto, mas a política de retenção do provedor externo deve ser considerada antes do uso em produção.
- Saídas de LLM são tratadas como conteúdo não confiável e devem continuar validadas pela interface.
- Para produção, recomenda-se adicionar rate limiting, autenticação de usuários, logging sem dados pessoais, monitoramento de custo e uma estratégia de cache/RAG conforme o uso.
