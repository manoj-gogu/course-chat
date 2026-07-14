import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

_model = SentenceTransformer("all-MiniLM-L6-v2")
_index: faiss.IndexFlatIP | None = None
_chunks: list[str] = []


def build_index(chunks: list[str]) -> None:
    global _index, _chunks
    _chunks = chunks
    embeddings = _model.encode(chunks, normalize_embeddings=True).astype("float32")
    _index = faiss.IndexFlatIP(embeddings.shape[1])
    _index.add(embeddings)


def retrieve(query: str, top_k: int = 20) -> list[tuple[str, float]]:
    if _index is None or not _chunks:
        return []
    q_emb = _model.encode([query], normalize_embeddings=True).astype("float32")
    scores, indices = _index.search(q_emb, min(top_k, len(_chunks)))
    return [(_chunks[i], float(scores[0][j])) for j, i in enumerate(indices[0]) if i >= 0]
