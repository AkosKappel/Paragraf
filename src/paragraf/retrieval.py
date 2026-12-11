"""Retrieval strategies (docs/features/search.md). Evaluation decides the default."""

from collections.abc import Callable
from typing import Literal

import numpy as np
import psycopg

from paragraf import db

Strategy = Literal["vector", "hybrid", "rerank"]
STRATEGIES: tuple[Strategy, ...] = ("vector", "hybrid", "rerank")
DEFAULT: Strategy = "rerank"

# (question, candidates) -> the same candidates, best first
Reranker = Callable[[str, list[db.Hit]], list[db.Hit]]

CANDIDATES = 50  # taken from each list before fusing
# Vector search has every expected § in its top 20 on the eval set (recall@20 1.00).
RERANK_CANDIDATES = 20
RRF_K = 60  # the usual constant from the RRF paper; damps the weight of top ranks


def rrf(rankings: list[list[db.Hit]], k: int) -> list[db.Hit]:
    """Reciprocal rank fusion: each list adds 1 / (RRF_K + rank) to a chunk's score.

    Only ranks count, so lists with incomparable scores (cosine, ts_rank) can be merged."""
    scores: dict[tuple[str, str], float] = {}
    chunks: dict[tuple[str, str], db.Chunk] = {}
    for hits in rankings:
        for rank, hit in enumerate(hits, start=1):
            key = (hit.chunk.law, hit.chunk.anchor)
            scores[key] = scores.get(key, 0.0) + 1 / (RRF_K + rank)
            chunks[key] = hit.chunk
    best = sorted(scores, key=scores.__getitem__, reverse=True)[:k]
    return [db.Hit(chunks[key], scores[key]) for key in best]


def retrieve(
    conn: psycopg.Connection,
    question: str,
    vector: np.ndarray,
    k: int,
    strategy: Strategy,
    reranker: Reranker | None = None,
) -> list[db.Hit]:
    if strategy == "vector":
        return db.vector_search(conn, vector, k)
    if strategy == "rerank":
        if reranker is None:
            raise ValueError("the rerank strategy needs a reranker")
        candidates = db.vector_search(conn, vector, max(k, RERANK_CANDIDATES))
        return reranker(question, candidates)[:k]
    return rrf(
        [
            db.vector_search(conn, vector, CANDIDATES),
            db.keyword_search(conn, question, CANDIDATES),
        ],
        k,
    )
