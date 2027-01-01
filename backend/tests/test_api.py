import logging
from datetime import date

import psycopg
import pytest
from fastapi.testclient import TestClient
from pydantic_ai.exceptions import ContentFilterError, ModelAPIError, UnexpectedModelBehavior

from paragraf import api, guard, pipeline
from paragraf.answer import ModelAnswer
from paragraf.db import Chunk, Hit

HITS = [
    Hit(Chunk("311/2001", date(2026, 12, 2), f"paragraf-{n}", f"§ {n}", "", "text"), 0.5)
    for n in (62, 63)
]

client = TestClient(api.app)  # outside a `with` block, so the model is not loaded


@pytest.fixture(autouse=True)
def fresh_limits(monkeypatch):
    monkeypatch.setattr(guard, "limiter", guard.RateLimiter(per_client=2, window=3600, per_day=99))
    monkeypatch.delenv("TURNSTILE_SECRET_KEY", raising=False)


def test_ask_returns_the_answer_with_numbered_citations(monkeypatch):
    monkeypatch.setattr(pipeline, "retrieve", lambda *args: HITS)
    output = ModelAnswer(supported=True, answer="Dva mesiace [2].", sources=[2])
    monkeypatch.setattr(pipeline, "complete", lambda *args, **kwargs: output)

    response = client.post("/ask", json={"question": "Aká je výpovedná doba?"})

    assert response.status_code == 200
    body = response.json()
    assert body["answer"] == "Dva mesiace [2]."
    assert body["language"] == "sk"
    [citation] = body["citations"]
    assert (citation["n"], citation["label"], citation["law_name"]) == (2, "§ 63", "Zákonník práce")
    assert citation["url"].endswith("/ZZ/2001/311/20261202.html#paragraf-63")


def test_ask_without_support_returns_no_answer(monkeypatch):
    monkeypatch.setattr(pipeline, "retrieve", lambda *args: HITS)
    output = ModelAnswer(supported=False, answer="", sources=[])
    monkeypatch.setattr(pipeline, "complete", lambda *args, **kwargs: output)

    body = client.post("/ask", json={"question": "Koľko stojí diaľničná známka?"}).json()

    assert body == {"answer": None, "citations": [], "language": "sk"}


@pytest.mark.parametrize(
    ("error", "status"),
    [
        (ModelAPIError("test-model", "429 quota"), 503),
        (UnexpectedModelBehavior("output never matched the schema"), 503),
        (ContentFilterError("blocked"), 400),
    ],
)
def test_model_failure_is_reported(monkeypatch, error, status):
    def failing(*args, **kwargs):
        raise error

    monkeypatch.setattr(pipeline, "retrieve", lambda *args: HITS)
    monkeypatch.setattr(pipeline, "complete", failing)

    response = client.post("/ask", json={"question": "Aká je výpovedná doba?"})

    assert response.status_code == status
    assert "language model" in response.json()["detail"]


def test_invalid_questions_are_rejected_and_not_counted():
    assert client.post("/ask", json={"question": "?"}).status_code == 422
    assert client.get("/search", params={"q": "?"}).status_code == 422
    assert guard.limiter.today == 0


def test_text_the_database_refuses_is_a_422(monkeypatch):
    def refused(*args):
        raise psycopg.DataError("PostgreSQL text fields cannot contain NUL (0x00) bytes")

    monkeypatch.setattr(api, "retrieve", refused)

    response = client.get("/search", params={"q": "a\0bc", "strategy": "hybrid"})

    assert response.status_code == 422
    assert "characters" in response.json()["detail"]


def test_questions_stay_out_of_the_access_log(caplog):
    log = logging.getLogger("uvicorn.access")
    with caplog.at_level(logging.INFO, logger="uvicorn.access"):
        # As uvicorn logs a request.
        arguments = ("192.0.2.1:5", "GET", "/search?q=rozvod&k=8", "1.1", 200)
        log.info('%s - "%s %s HTTP/%s" %d', *arguments)
    assert caplog.messages == ['192.0.2.1:5 - "GET /search HTTP/1.1" 200']


def test_rate_limit_is_a_429(monkeypatch):
    monkeypatch.setattr(pipeline, "retrieve", lambda *args: HITS)
    output = ModelAnswer(supported=False, answer="", sources=[])
    monkeypatch.setattr(pipeline, "complete", lambda *args, **kwargs: output)
    question = {"question": "Aká je výpovedná doba?"}

    assert [client.post("/ask", json=question).status_code for _ in range(3)] == [200, 200, 429]


def test_failed_bot_check_is_a_403(monkeypatch):
    monkeypatch.setenv("TURNSTILE_SECRET_KEY", "secret")

    response = client.post("/ask", json={"question": "Aká je výpovedná doba?"})

    assert response.status_code == 403


def test_page_data_is_served():
    assert client.get("/config").json() == {"turnstile_site_key": None}
    assert any(law["name"] == "Zákonník práce" for law in client.get("/laws").json())


def test_health_answers_get_and_head():
    assert client.get("/health").json() == {"status": "ok"}
    assert client.head("/health").status_code == 200
