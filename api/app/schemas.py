from pydantic import BaseModel, Field


class RAGQuery(BaseModel):
    query: str = Field(..., description="Natural language query")
    city: str | None = Field(default=None, description="City filter (optional)")
    top_k: int = Field(default=5, ge=1, le=50, description="Top-k passages (stub)")


class RAGResponse(BaseModel):
    answer: str
    citations: list[dict]
    meta: dict
