from datetime import date

from paragraf.answer import ModelAnswer, resolve
from paragraf.db import Chunk, Hit

HITS = [
    Hit(Chunk("311/2001", date(2026, 12, 2), f"paragraf-{n}", f"§ {n}", "", "text"), 0.5)
    for n in (62, 63, 64)
]


def test_keeps_only_citations_of_given_sources():
    output = ModelAnswer(
        language="Slovak", supported=True, answer="Dva mesiace [2].", sources=[2, 2, 0, 7]
    )

    result = resolve(output, HITS)

    assert result.text == "Dva mesiace [2]."
    assert result.citations == [HITS[1]]


def test_not_found_when_unsupported_or_nothing_valid_cited():
    assert resolve(ModelAnswer(supported=False, answer="", sources=[]), HITS).text == ""
    assert resolve(ModelAnswer(supported=True, answer="Áno.", sources=[9]), HITS).text == ""
    assert resolve(ModelAnswer(supported=True, answer=" ", sources=[1]), HITS).text == ""
