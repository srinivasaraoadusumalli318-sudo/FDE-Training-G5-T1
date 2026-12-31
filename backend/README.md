# SDC backend

Python 3.12+, managed with [uv](https://docs.astral.sh/uv/).

```bash
uv sync                       # create .venv and install deps (incl. dev group)
cp .env.example .env          # local config; SDC_USE_STUB_LLM=true needs no AWS
uv run sdc-api                # FastAPI on http://localhost:8000  (docs at /docs)
uv run pytest                 # tests
uv run ruff check . && uv run ruff format --check .
uv run python evals/run_evals.py   # offline eval over evals/golden_set.jsonl
```

Add a dependency: `uv add <pkg>` (runtime) or `uv add --dev <pkg>` (dev only).

## Layout

| Path | Purpose | Increment |
|---|---|---|
| `src/sdc/config.py` | Settings from env (`SDC_*`) | 1.0 |
| `src/sdc/models.py` | Domain types: `BreakType`, `Break`, `TriageResult` | 2.1 |
| `src/sdc/llm/` | Bedrock Converse client + offline stub | 1.0, 2.1 |
| `src/sdc/agent/` | LangGraph agent: `state.py`, `graph.py`, `nodes/` | 2.6, 2.8 |
| `src/sdc/rag/` | SOP ingest + retriever (Bedrock KB) | 2.3–2.5 |
| `src/sdc/mcp_servers/` | Read-only trade / SSI lookup MCP servers | 2.2, 2.7 |
| `src/sdc/integrations/` | Settlement Core batch file (legacy, no API) | 3.4 |
| `src/sdc/guardrails/` | PII redaction, guardrail config | 3.7 |
| `src/sdc/observability/` | Langfuse / tracing setup | 4.3 |
| `src/sdc/api/` | FastAPI front door for the ops console | 3.3 |
| `evals/` | Golden set + offline eval runner | 2.5, 4.1–4.2 |
