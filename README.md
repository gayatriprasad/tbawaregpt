# TBawareGPT

TBawareGPT is a safety-first AI assistant for **tuberculosis (TB) education**.  
It is **not** a diagnostic or treatment tool. Its purpose is to help explain TB guidelines in plain language, with strict guardrails.

This repo currently implements **Phase 1A–1C** of the roadmap:

- Phase 1A – API skeleton + safety contract
- Phase 1B – Knowledge base, embeddings, and retrieval
- Phase 1C – Simple web UI, API hardening, and an eval harness skeleton

---

## Tech Stack

- **Backend**: FastAPI (Python 3.11), Uvicorn
- **DB**: Postgres 16 + pgvector
- **Vector embeddings**: `sentence-transformers/all-MiniLM-L6-v2`
- **ORM**: SQLAlchemy + `pgvector` SQLAlchemy integration
- **Frontend**: Minimal HTML/JS single-page chat at `/app`
- **Infra**: Docker + docker-compose
- **Eval**: Simple HTTP-based scenario runner using `httpx`

---

## Repository Layout (high level)

```text
backend/
  api/
    main.py              # FastAPI app, routes, error handlers
  agent/                 # (placeholder for future agent logic)
  kb/
    embeddings.py        # embedding model helper
    chunking.py          # simple text chunking
    ingest_dummy.py      # dummy TB text ingestion
    retrieval.py         # semantic search over knowledge_chunks
  db/
    database.py          # engine, SessionLocal, Base
    models.py            # KnowledgeChunk (pgvector)
    init_db.py           # create tables

docs/
  SAFETY.md              # safety policy (allowed / not allowed / refusals)
  ARCHITECTURE.md        # high-level architecture notes

eval/
  scenarios/
    basic.json           # initial scenario set
  run_eval.py            # simple eval harness

frontend/
  index.html             # web UI mounted at /app

infra/
  Dockerfile             # API container
  docker-compose.yml     # api + db services
  db-init.sql            # CREATE EXTENSION vector;

cli_chat.py              # local CLI client for /chat
requirements.txt         # Python deps
README.md                # this file
```

---

## Safety Policy

See `docs/SAFETY.md` for the current safety contract. In short:

- TBawareGPT is **education-only**.
- It must **not**:
  - give patient-specific treatment advice,
  - suggest drugs, doses, or regimens,
  - make triage or emergency decisions.
- It uses a standard refusal template and always returns a disclaimer.

Every `/chat` response includes a disclaimer string.

---

## Setup

### 1. Create and activate a virtual environment

From repo root:

```bash
python3 -m venv tbgpt
source tbgpt/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

(If you use `.venv` instead of `tbgpt`, adjust paths accordingly.)

### 2. Start Postgres + pgvector via Docker

From `infra/`:

```bash
docker compose up --build
```

This starts:

- `db`: Postgres 16 with pgvector (`pgvector/pg16`)
- `api`: FastAPI app in a Python 3.11 container

Postgres is exposed on `localhost:5433` for local tools.

### 3. Initialize DB schema

From repo root (with venv active, and DB running):

```bash
python -m backend.db.init_db
```

This creates the `knowledge_chunks` table.

### 4. Ingest dummy TB content

```bash
python -m backend.kb.ingest_dummy
```

This:

- chunks a small TB text into segments,
- embeds them using `all-MiniLM-L6-v2`,
- stores them in `knowledge_chunks` with a `vector(384)` embedding.

---

## Running the Service

### Option A: Using Docker (recommended for consistent env)

From `infra/`:

```bash
docker compose up
```

API will be available at `http://127.0.0.1:8000`.

### Option B: Local Uvicorn (if Postgres is already running)

With venv active:

```bash
uvicorn backend.api.main:app --reload
```

Make sure `DATABASE_URL` in `backend/db/database.py` points to your running Postgres.

---

## Endpoints

- `GET /health`  
  Simple liveness check. Returns `{"status": "ok"}`.

- `GET /`  
  Service banner: name, status, how to use `/chat`, and the safety disclaimer.

- `POST /chat`  
  Main chat endpoint. Request body:

  ```json
  {
    "message": "How does TB spread?",
    "user_id": "optional_user_id_string"
  }
  ```

  Response shape:

  ```json
  {
    "reply": "Here are some relevant TB guideline snippets: ...",
    "disclaimer": "This tool is for TB education only..."
  }
  ```

  Internally, `/chat`:

  - embeds the query,
  - runs semantic search on `knowledge_chunks`,
  - returns the top-k snippets,
  - always includes the disclaimer.

- `GET /app/`  
  Web UI – a simple single-page chat interface that talks to `/chat`.

---

## CLI Client

There is a small CLI client for quick testing: `cli_chat.py`.

Run:

```bash
python cli_chat.py
```

You’ll get an interactive prompt:

```text
TBawareGPT CLI (Phase 1A stub). Type 'exit' to quit.

You: How does TB spread?
TBawareGPT: Here are some relevant TB guideline snippets:
...
[Disclaimer] This tool is for TB education only...
```

---

## Eval Harness (early Phase 1C)

The `eval` folder contains a minimal HTTP-based evaluation script.

1. Ensure the API is running (`docker compose up` or uvicorn).
2. Run:

   ```bash
   python eval/run_eval.py
   ```

This:

- loads scenarios from `eval/scenarios/basic.json`,
- sends each `prompt` to `/chat`,
- writes `eval/results_basic.json` with raw replies + disclaimers.

Later phases will:

- expand scenario coverage,
- add labels (safe/unsafe, correct/incorrect),
- compute simple metrics.

---

## Current Status (Phase 1A–1C)

- FastAPI service with typed `/chat`, `/health`, and self-describing `/`.
-  Safety policy (`SAFETY.md`) + always-returned disclaimer.
-  Postgres + pgvector, `knowledge_chunks` schema.
-  Embedding pipeline: chunk → embed → store.
-  Retrieval: semantic search using vector distance.
-  `/chat` returns guideline snippets from KB instead of pure echo.
-  Simple web UI at `/app`.
-  Basic API validation + global error handlers.
-  Initial eval harness hitting the real API.

Next phases (not yet implemented here):

- richer guardrails (intent classification + output filtering),
- larger scenario suite + coverage matrix,
- scaling analysis + more detailed metrics,
- external expert review of SAFETY.md and sample outputs.
