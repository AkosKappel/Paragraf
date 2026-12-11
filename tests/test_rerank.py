from datetime import date

from paragraf.db import Chunk, Hit
from paragraf.rerank import reorder

HITS = [Hit(Chunk("40/1964", date(2026, 7, 31), a, a, "", ""), 0.5) for a in "abcd"]


def anchors(hits: list[Hit]) -> list[str]:
    return [h.chunk.anchor for h in hits]


def test_ranked_sources_first_then_the_rest_in_old_order():
    assert anchors(reorder([3, 1], HITS)) == ["c", "a", "b", "d"]


def test_unknown_and_repeated_numbers_are_ignored():
    assert anchors(reorder([0, 4, 4, 9, 2], HITS)) == ["d", "b", "a", "c"]
    assert anchors(reorder([], HITS)) == ["a", "b", "c", "d"]
