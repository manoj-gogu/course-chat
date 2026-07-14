from sentence_transformers import CrossEncoder

_reranker = CrossEncoder("cross-encoder/ms-marco-MiniLM-L-6-v2")


def rerank(query: str, candidates: list[tuple[str, float]], top_k: int = 5) -> list[dict]:
    if not candidates:
        return []
    pairs = [[query, chunk] for chunk, _ in candidates]
    scores = _reranker.predict(pairs)
    ranked = sorted(zip(scores, candidates), key=lambda x: x[0], reverse=True)
    return [
        {"chunk": chunk, "retrieval_score": float(ret_score), "rerank_score": float(rr_score)}
        for rr_score, (chunk, ret_score) in ranked[:top_k]
    ]
