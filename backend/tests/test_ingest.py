from datetime import date

import numpy as np

from paragraf import ingest
from paragraf.ingest import Law


def test_embeds_only_changed_texts(monkeypatch):
    embedded = []

    def fake_embed(texts):
        embedded.extend(texts)
        return [np.array([len(text)]) for text in texts]

    monkeypatch.setattr(ingest, "embed", fake_embed)
    known = {"kept": np.array([-1])}

    result = ingest.embed_changed(["new", "kept", "newer"], known)

    assert embedded == ["new", "newer"]
    assert [int(e[0]) for e in result] == [3, -1, 5]


def test_outdated_ignores_versions_not_yet_in_force(monkeypatch):
    index = (
        b'<a href="20260901.html">a</a> <a href="20270101.html">b</a> <a href="20280101.html">c</a>'
    )
    monkeypatch.setattr(ingest, "fetch", lambda url: index)
    old = Law("1/2020", "Old", date(2026, 9, 1))
    current = Law("2/2020", "Current", date(2027, 1, 1))

    assert ingest.outdated([old, current], date(2027, 1, 1)) == [(old, date(2027, 1, 1))]
    assert ingest.outdated([old], date(2026, 12, 31)) == []
