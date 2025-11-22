from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="TBawareGPT API")


DISLAIMER_TEXT = (
    "This tool is for TB education only. It cannot provide patient-specific "
    "medical advice, diagnosis, or treatment recommendations."
)


class ChatRequest(BaseModel):
    user_id: str | None = None
    message: str


class ChatResponse(BaseModel):
    reply: str
    disclaimer: str = DISLAIMER_TEXT


@app.get("/")
def root():
    return {
        "service": "TBawareGPT",
        "status": "running",
        "note": "Use /chat (POST) for conversations and /docs for API documentation.",
        "disclaimer": DISLAIMER_TEXT,
    }


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/chat", response_model=ChatResponse)
def chat(req: ChatRequest):
    # Phase 1A: simple echo + safety disclaimer stub
    reply = (
        "TBawareGPT (stub): I’m not yet using TB guidelines. "
        "Right now I just echo your message: "
        f"'{req.message}'"
    )
    return ChatResponse(reply=reply)
