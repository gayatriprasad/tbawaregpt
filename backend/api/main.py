import logging

from fastapi import FastAPI, Depends, Request
from fastapi.staticfiles import StaticFiles
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError

from pydantic import BaseModel, Field
from sqlalchemy.orm import Session

from backend.db.database import SessionLocal
from backend.kb.retrieval import search_similar

app = FastAPI(title="TBawareGPT API")
app.mount("/app", StaticFiles(directory="frontend", html=True), name="frontend")

logger = logging.getLogger(__name__)

DISCLAIMER_TEXT = (
    "This tool is for TB education only. It cannot provide patient-specific "
    "medical advice, diagnosis, or treatment recommendations."
)


class ChatRequest(BaseModel):
    user_id: str | None = None
    message: str = Field(..., min_length=1, max_length=2000)


class ChatResponse(BaseModel):
    reply: str
    disclaimer: str = DISCLAIMER_TEXT


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    return JSONResponse(
        status_code=422,
        content={"detail": "Invalid request payload", "errors": exc.errors()},
    )


@app.exception_handler(Exception)
async def generic_exception_handler(request: Request, exc: Exception):
    logger.exception("Unhandled error", exc_info=exc)
    return JSONResponse(
        status_code=500,
        content={"detail": "Internal server error"},
    )


@app.get("/")
def root():
    return {
        "service": "TBawareGPT",
        "status": "running",
        "note": "Use /chat (POST) for conversations and /docs for API documentation.",
        "disclaimer": DISCLAIMER_TEXT,
    }


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/chat", response_model=ChatResponse)
def chat(req: ChatRequest, db: Session = Depends(get_db)):
    # RAG-style stub: retrieve top-k chunks and surface them
    results = search_similar(db, req.message, k=3)

    if not results:
        reply = (
            "I don’t yet have any TB guideline content stored, "
            f"so I can only echo your message: '{req.message}'"
        )
    else:
        lines: list[str] = ["Here are some relevant TB guideline snippets:"]
        for r in results:
            section = r.section_ref or "unknown section"
            snippet = r.content.strip().replace("\n", " ")
            if len(snippet) > 220:
                snippet = snippet[:220] + "..."
            lines.append(f"- ({section}) {snippet}")
        reply = "\n".join(lines)

    return ChatResponse(reply=reply)
