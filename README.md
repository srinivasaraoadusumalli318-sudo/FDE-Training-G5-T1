# Settlement Desk Copilot (SDC)

A multi-step AI copilot that helps Northbridge Securities' (fictional) settlement analysts clear
**trade breaks** faster without adding risk. Brief: [`docs/Evolving_Project_Settlement_Desk_Copilot.pdf`](docs/Evolving_Project_Settlement_Desk_Copilot.pdf).

## Team roles (Sprint 1)

| Member | Role |
|---|---|
| M1 | Client Lead |
| M2 | Solution Architect |
| M3 | AI Builder |
| M4 | Platform and DevOps |
| M5 | Trust and Eval |

## Repo layout

```
backend/            Python (uv, ruff, pytest) - FastAPI + LangGraph agent + MCP tools
  src/sdc/
    agent/          graph.py, state.py, triage.py, nodes/   (Appendix A2 reference graph)
    rag/            ingest.py, retriever.py                  (SOP knowledge base)
    mcp_servers/    trade_lookup/, ssi_lookup/               (read-only MCP tools)
    integrations/   settlement_batch.py                      (legacy core, batch file only)
    guardrails/     redaction + Bedrock Guardrails config
    observability/  logging / Langfuse
    api/            FastAPI routes used by the ops console
  tests/            unit/ and api/
  evals/            golden_set.jsonl, run_evals.py
frontend/           React + TypeScript (Vite, Vitest, Testing Library) - analyst ops console
data/               synthetic data only (sample fixtures, SOPs)
docs/               01-discovery ... 07-runbook, role-logs/
infra/              CDK or Terraform
.github/workflows/  CI: lint + tests for both halves, eval run
```

## Quick start

```bash
# backend  (terminal 1)
cd backend
uv sync
cp .env.example .env            # SDC_USE_STUB_LLM=true runs fully offline
uv run sdc-api                  # http://127.0.0.1:8000/docs

# frontend (terminal 2)
cd frontend
npm install
npm run dev                     # http://localhost:5173
```

To use Bedrock for real, set `SDC_USE_STUB_LLM=false` and make sure AWS credentials (for example the
SageMaker execution role) have `bedrock:InvokeModel` on `SDC_BEDROCK_MODEL_ID`.

## Checks (same as CI)

```bash
cd backend  && uv run ruff check . && uv run ruff format --check . && uv run pytest
cd frontend && npm run lint && npm test && npm run build
```

## How it works today (skeleton)

`POST /api/runs` starts the agent: **intake → classify → retrieve SOP → lookup trade/SSI →
propose → approve (pauses)**. Low-confidence breaks are escalated instead. The graph does
nothing more until `POST /api/runs/{id}/decision` sends `approve` / `edit` / `reject`.
Only then does it reach `act`, which is currently a stub.

## Conventions

- Small PRs, one per increment, reviewed by someone in a **different role**.
- Disclose AI-assisted commits in the PR; the author must be able to explain every line.
- No real client data, no secrets, no model keys in the repo, notebooks or logs.
- PRs touching prompts or retrieval run the offline eval (blocking from Sprint 4).
