from datetime import datetime, timezone

from fastapi import Depends, FastAPI

from api.app.deps import Settings, get_settings
from api.app.schemas import RAGQuery, RAGResponse

app = FastAPI(title="CIS API", version="0.1.0", docs_url="/docs", redoc_url="/redoc")


@app.get("/healthz")
def healthz(settings: Settings = Depends(get_settings)):
    return {
        "status": "ok",
        "app": settings.app_name,
        "env": settings.app_env,
        "time_utc": datetime.now(timezone.utc).isoformat(),
        "version": "0.1.0",
    }


@app.post("/v1/rag/query", response_model=RAGResponse)
def rag_query(req: RAGQuery, settings: Settings = Depends(get_settings)):
    answer = (
        f"[STUB] Received query='{req.query}'"
        + (f" for city='{req.city}'" if req.city else ".")
        + " RAG not wired yet"
    )
    citations = [
        {
            "source_id": "stub://bootstrap",
            "url": "https://example.com/cis/bootstrap",
            "retrieved_at": datetime.now(timezone.utc).isoformat(),
        }
    ]
    meta = {
        "top_k": req.top_k,
        "model": "none (stub)",
        "policy": {"citations_required": True, "freshness": "n/a"},
    }
    return RAGResponse(answer=answer, citations=citations, meta=meta)
