"""BriefReady FastAPI Starter — Harivarshan (Backend & AI Pipeline)."""
import re
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

app = FastAPI(title="BriefReady API", version="1.0.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"],
)

VAGUE_TERMS = ["modern", "quickly", "asap", "simple", "clean", "fast", "basic", "nice", "soon"]

class AnalyzeRequest(BaseModel):
    raw_text: str = Field(..., min_length=3, max_length=10000)
    ephemeral_mode: bool = True

@app.get("/api/v1/health")
def health():
    return {"status": "ok", "service": "briefready-api"}

@app.post("/api/v1/analyze")
def analyze(req: AnalyzeRequest):
    text = req.raw_text
    pii_count = 0
    if req.ephemeral_mode:
        text, n1 = re.subn(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", "[EMAIL]", text)
        text, n2 = re.subn(r"(\+?\d[\d\s-]{8,14}\d)", "[PHONE]", text)
        pii_count = n1 + n2
    flagged = [w for w in VAGUE_TERMS if re.search(rf"\b{w}\b", req.raw_text, re.I)]
    return {"scrubbed_text": text, "vague_terms": flagged, "pii_redacted": pii_count}
