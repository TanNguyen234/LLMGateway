# OMNIGATE (LLM Gateway)

OMNIGATE is a standalone, reusable AI proxy routing service built with **LiteLLM**, **Langfuse**, and **Prometheus**. It acts as a resilient, single entry point for developer setups and AI Coding Agents, providing automatic failover, load balancing, caching, rate-limiting, cost tracking, and deep observability.

---

## Features

- **Sequential Failover & Load Balancing**: Configured to route calls to a primary provider (`groq`) and automatically fall back to secondary (`gemini`) or tertiary (`openrouter`) providers if failures occur.
- **Model-Level Rate Limiting**: Actively prevents overload and monitors request limits (`rpm`) on a per-model basis.
- **Cost Tracking**: Embedded token pricing maps under `model_info` for exact cost metrics.
- **In-Memory Caching**: Speeds up repeating exact-match queries and reduces cost with in-memory caching (`local` cache params).
- **Multi-Output Observability**: Connects to **Langfuse** for detailed tracing and **Prometheus** for system health metrics via `/metrics`.
- **Dockerized Deployment**: Fully containerized setup, targetable to Hugging Face Spaces, Render, or self-hosted VMs.

---

## Directory Structure

```
d:\Download\LLMGateway\
├── .github/workflows/
│   └── ci.yml               # GitHub Actions CI workflow
├── Dockerfile               # Slim Docker packaging
├── docker-compose.yml       # Docker compose setup
├── config.yaml              # LiteLLM routing configuration
├── requirements.txt         # Package requirements
├── .env                     # Local credentials (git-ignored)
├── .env.example             # Credential template
└── test_gateway.py          # Routing validation script
```

---

## Setup & Running

### 1. Configure Environment Variables
Copy `.env.example` to `.env` and fill in your keys:
```bash
cp .env.example .env
```

Review and set your credentials:
```env
LITELLM_MASTER_KEY=sk-omnigate-2026-xyz
GROQ_API_KEY=your_groq_api_key
GEMINI_API_KEY=your_gemini_api_key
OPENROUTER_API_KEY=your_openrouter_api_key
LANGFUSE_PUBLIC_KEY=your_langfuse_public_key
LANGFUSE_SECRET_KEY=your_langfuse_secret_key
```

### 2. Run the Gateway
Use Docker Compose to build and start the service:
```bash
docker compose up --build -d
```
The gateway will start listening on port `8000`.

### 3. Verify Routing and Features
Run the local validation script (make sure `requests` package is installed):
```bash
python test_gateway.py
```

This script will run tests against the following endpoints:
1. `/health/readiness` (Readiness checks)
2. `/v1/chat/completions` (Chat completion routing and master key authentication checks)
3. `/v1/embeddings` (Embedding routing)
4. `/metrics` (Prometheus metrics validation)
