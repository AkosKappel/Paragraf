from datetime import date

from fastapi.testclient import TestClient
from pydantic_ai.exceptions import ModelAPIError

from paragraf import api, pipeline
from paragraf.answer import ModelAnswer
from paragraf.db import Chunk, Hit

HITS = [
    Hit(Chunk("311/2001", date(2026, 12, 2), f"paragraf-{n}", f"§ {n}", "", "text"), 0.5)
    for n in (62, 63)
]

client = TestClient(api.app)  # outside a `with` block, so the model is not loaded


def test_ask_returns_the_answer_with_numbered_citations(monkeypatch):
    monkeypatch.setattr(pipeline, "retrieve", lambda *args: HITS)
    output = ModelAnswer(supported=True, answer="Dva mesiace [2].", sources=[2])
    monkeypatch.setattr(pipeline, "complete", lambda *args, **kwargs: output)

    response = client.post("/ask", json={"question": "Aká je výpovedná doba?"})

    assert response.status_code == 200
    body = response.json()
    assert body["answer"] == "Dva mesiace [2]."
    [citation] = body["citations"]
    assert (citation["n"], citation["label"], citation["law_name"]) == (2, "§ 63", "Zákonník práce")
    assert citation["url"].endswith("/ZZ/2001/311/20261202.html#paragraf-63")


def test_ask_without_support_returns_no_answer(monkeypatch):
    monkeypatch.setattr(pipeline, "retrieve", lambda *args: HITS)
    output = ModelAnswer(supported=False, answer="", sources=[])
    monkeypatch.setattr(pipeline, "complete", lambda *args, **kwargs: output)

    body = client.post("/ask", json={"question": "Koľko stojí diaľničná známka?"}).json()

    assert body == {"answer": None, "citations": []}


def test_model_failure_is_a_503(monkeypatch):
    def failing(*args, **kwargs):
        raise ModelAPIError("test-model", "429 quota")

    monkeypatch.setattr(pipeline, "retrieve", lambda *args: HITS)
    monkeypatch.setattr(pipeline, "complete", failing)

    assert client.post("/ask", json={"question": "Aká je výpovedná doba?"}).status_code == 503


def test_short_question_is_rejected():
    assert client.post("/ask", json={"question": "?"}).status_code == 422
