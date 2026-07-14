import httpx
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from services.retrieval import build_index, retrieve
from services.reranker import rerank

app = FastAPI(title="Course Chat Retrieval Service")

INDEXING_SERVICE_URL = "http://indexing-service:8080"


class IndexRequest(BaseModel):
    course_code: str
    syllabus_text: str


class QueryRequest(BaseModel):
    course_code: str
    question: str
    top_k: int = 5


class QueryResponse(BaseModel):
    course_code: str
    question: str
    results: list[dict]
    latency_ms: float


@app.post("/index", status_code=201)
async def index_syllabus(req: IndexRequest):
    async with httpx.AsyncClient() as client:
        resp = await client.post(
            f"{INDEXING_SERVICE_URL}/syllabi/chunk",
            json={"course_code": req.course_code, "text": req.syllabus_text},
            timeout=30,
        )
        resp.raise_for_status()
    chunks: list[str] = resp.json()["chunks"]
    build_index(chunks)
    return {"course_code": req.course_code, "chunks_indexed": len(chunks)}


@app.post("/query", response_model=QueryResponse)
async def query_syllabus(req: QueryRequest):
    import time
    start = time.perf_counter()
    candidates = retrieve(req.question, top_k=20)
    if not candidates:
        raise HTTPException(status_code=404, detail="No index found. Index a syllabus first.")
    results = rerank(req.question, candidates, top_k=req.top_k)
    latency_ms = (time.perf_counter() - start) * 1000
    return QueryResponse(
        course_code=req.course_code,
        question=req.question,
        results=results,
        latency_ms=round(latency_ms, 2),
    )


@app.get("/health")
def health():
    return {"status": "ok"}
