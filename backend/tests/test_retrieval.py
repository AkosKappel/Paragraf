from datetime import date

from paragraf import db
from paragraf.db import Chunk, Hit
from paragraf.retrieval import RRF_K, interleave, retrieve, rrf


def hits(*anchors: str) -> list[Hit]:
    return [Hit(Chunk("311/2001", date(2026, 12, 2), a, a, "", ""), 0.0) for a in anchors]


def test_rrf_favours_chunks_found_by_both_lists():
    vector = hits("a", "b", "c")
    keyword = hits("c", "d")

    fused = rrf([vector, keyword], k=2)

    assert [h.chunk.anchor for h in fused] == ["c", "a"]
    assert fused[0].score == 1 / (RRF_K + 3) + 1 / (RRF_K + 1)


def test_rrf_with_one_empty_list_keeps_the_other_order():
    assert [h.chunk.anchor for h in rrf([hits("x", "y"), []], k=5)] == ["x", "y"]


def test_interleave_alternates_and_drops_repeats():
    merged = interleave(hits("a", "b", "c"), hits("b", "d"))

    assert [h.chunk.anchor for h in merged] == ["a", "b", "d", "c"]


def test_rewrite_strategy_interleaves_without_reranking(monkeypatch):
    results = {"question": hits("a", "b"), "rewritten": hits("c", "a")}
    monkeypatch.setattr(db, "vector_search", lambda conn, vector, k: results[vector])

    found = retrieve(None, "?", "question", 2, "rewrite", rewriter=lambda q: "rewritten")

    assert [h.chunk.anchor for h in found] == ["c", "a"]
