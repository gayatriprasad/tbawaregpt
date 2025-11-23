# TBawareGPT Architecture (v0)

## Current Scope (Phase 1A)

- FastAPI service with `/health`, `/` and `/chat`
- CLI client for local interaction
- Safety policy in `SAFETY.md` that governs allowed behaviour

## Planned Major Components

- Agent layer (intent classification, guardrails, routing)
- Knowledge base (Postgres + pgvector, RAG over TB guidelines)
- Evaluation harness (scenario suite, red-teaming, metrics)
- Observability (logging, basic analytics)
