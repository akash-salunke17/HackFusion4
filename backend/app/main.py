"""OWNER: A. App factory. Imports agents/ and intelligence/ via PYTHONPATH=<repo root>."""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="HackFusion Grievance API", version="0.1.0")
app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:5173"], allow_methods=["*"], allow_headers=["*"])


def envelope(data=None, error=None):
    from datetime import datetime, timezone
    return {"success": error is None, "data": data, "error": error,
            "meta": {"request_id": "req_dev", "timestamp": datetime.now(timezone.utc).isoformat()}}


@app.get("/api/v1/health")
def health():
    # TODO(A): real checks for db, llm, embeddings, langfuse, stt
    return envelope({"db": "down", "llm": "down", "embeddings": "down", "langfuse": "down", "stt": "down"})
