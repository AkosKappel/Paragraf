"""Retrieval strategies (docs/features/search.md). Evaluation decides the default."""

from collections.abc import Callable
from itertools import chain, zip_longest
from typing import Literal

import numpy as np
import psycopg

from paragraf import db

Strategy = Literal["vector", "hybrid", "rewrite", "rerank"]
STRATEGIES: tuple[Strategy, ...] = ("vector", "hybrid", "rewrite", "rerank")
DEFAULT: Strategy = "rerank"
# The answering model reads all 20 candidates itself, so ranking them first only costs a
# call (docs/decisions/0015).
ANSWER_DEFAULT: Strategy = "rewrite"

# (question, candidates) -> the same candidates, best first
Reranker = Callable[[str, list[db.Hit]], list[db.Hit]]
# question -> the embedding of the question in the statutes' words, None if unavailable
Rewriter = Callable[[str], np.ndarray | None]

CANDIDATES = 50  # taken from each list before fusing
# Interleaving the rewritten and the original question's results puts every expected §
# of the eval set into the top 20 (docs/decisions/0014).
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


def interleave(first: list[db.Hit], second: list[db.Hit]) -> list[db.Hit]:
    """Takes the two rankings in turn and drops repeats, so the top of each gets in."""
    merged: dict[tuple[str, str], db.Hit] = {}
    for hit in chain.from_iterable(zip_longest(first, second)):
        if hit is not None:
            merged.setdefault((hit.chunk.law, hit.chunk.anchor), hit)
    return list(merged.values())


def retrieve(
    conn: psycopg.Connection,
    question: str,
    vector: np.ndarray,
    k: int,
    strategy: Strategy,
    reranker: Reranker | None = None,
    rewriter: Rewriter | None = None,
) -> list[db.Hit]:
    if strategy == "vector":
        return db.vector_search(conn, vector, k)
    if strategy in ("rewrite", "rerank"):
        n = max(k, RERANK_CANDIDATES)
        candidates = db.vector_search(conn, vector, n)
        if rewriter is not None and (rewritten := rewriter(question)) is not None:
            candidates = interleave(db.vector_search(conn, rewritten, n), candidates)[:n]
        if strategy == "rewrite":
            return candidates[:k]
        if reranker is None:
            raise ValueError("the rerank strategy needs a reranker")
        return reranker(question, candidates)[:k]
    return rrf(
        [
            db.vector_search(conn, vector, CANDIDATES),
            db.keyword_search(conn, question, CANDIDATES),
        ],
        k,
    )
