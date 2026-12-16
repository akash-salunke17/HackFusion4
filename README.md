# HackFusion Grievance AI

Agentic grievance redressal: multilingual voice/text intake, policy gate (sensitive cases never auto-closed),
RAG over past cases, duplicate grouping, proactive SLA escalation, and autonomous actions with full audit + traces.

## Layout and owners
| Folder | Owner | What |
|---|---|---|
| `contracts/` | all (frozen Hour 3) | JSON Schemas, fixtures, OpenAPI |
| `backend/` | A | API, DB, policy engine, actions, audit |
| `agents/` | B | LangGraph, intake + voice, policy/action agents, Langfuse |
| `intelligence/` | C | RAG, duplicates, SLA prediction, priority |
| `data/` | C | CSVs, loaders, seeds |
| `frontend/` | D | Citizen / officer / admin UI |
| `docs/`, `deploy/` | C | decisions, demo script, e2e, deploy |

See `docs/OWNERSHIP.md` for rules and dependencies.

## Quick start
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r backend/requirements.txt jsonschema
make validate            # contracts fixtures match schemas
make test                # unit tests (run from repo root: PYTHONPATH is set by the Makefile)
make api                 # backend on :8000 (/api/v1/health)
cd frontend && cp .env.example .env && npm install && npm run dev
```
**PYTHONPATH must include the repo root** (backend imports `agents/` and `intelligence/`).

## Hard rules (enforced in code, not only prompts)
1. A sensitive grievance is never closed automatically.
2. AI never rejects a complaint or decides liability (no `Rejected` status).
3. Identity-hiding cases are masked in department views, webhooks, notifications and traces.
4. Every AI action is logged as `AI_SYSTEM` (model, confidence, timestamp, reasoning).
5. Priority uses severity, urgency and affected population, never complaint count.
6. Nothing is sent to a real address. All data is synthetic.

## First 3 hours
Close V1 to V11 in `docs/decisions.md`, freeze `contracts/`, everyone merges a hello PR, then work only in your own folder.
