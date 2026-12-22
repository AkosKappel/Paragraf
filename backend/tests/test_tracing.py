from datetime import date

import pytest
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import SimpleSpanProcessor
from opentelemetry.sdk.trace.export.in_memory_span_exporter import InMemorySpanExporter

from paragraf import pipeline
from paragraf.answer import ModelAnswer
from paragraf.db import Chunk, Hit
from paragraf.rerank import Ranking
from paragraf.rewrite import Query

HITS = [
    Hit(Chunk("311/2001", date(2026, 12, 2), f"paragraf-{n}", f"§ {n}", "", "text"), 0.5)
    for n in (62, 63)
]


class FakeConnection:
    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return False


fallbacks = {}


def fake_complete(prompt, output_type, instructions, fallback=True):
    fallbacks[output_type] = fallback
    if output_type is Query:
        return Query(text="výpovedná doba")
    if output_type is Ranking:
        return Ranking(order=[2, 1])
    return ModelAnswer(supported=True, answer="Dva mesiace [1].", sources=[1])


@pytest.fixture
def exporter(monkeypatch):
    fallbacks.clear()
    exporter = InMemorySpanExporter()
    provider = TracerProvider()
    provider.add_span_processor(SimpleSpanProcessor(exporter))
    monkeypatch.setattr(pipeline, "tracer", provider.get_tracer("test"))
    monkeypatch.setattr(pipeline, "embed", lambda texts: [None])
    monkeypatch.setattr(pipeline.db, "connect", FakeConnection)
    monkeypatch.setattr(pipeline.retrieval.db, "vector_search", lambda conn, v, k: HITS)
    monkeypatch.setattr(pipeline, "complete", fake_complete)
    return exporter


def test_ask_answers_without_reranking(exporter):
    pipeline.ask("Aká je výpovedná doba?", 2, {"311/2001": "Zákonník práce"})

    names = {span.name for span in exporter.get_finished_spans()}
    assert names == {"ask", "retrieve", "embed", "rewrite", "answer"}
    # Rewriting may fall back to another model; answering may not (decision 0012).
    assert fallbacks == {Query: True, ModelAnswer: False}


def test_ask_traces_each_step(exporter):
    pipeline.ask("Aká je výpovedná doba?", 2, {"311/2001": "Zákonník práce"}, "rerank")

    spans = {span.name: span for span in exporter.get_finished_spans()}
    assert set(spans) == {"ask", "retrieve", "embed", "rewrite", "rerank", "answer"}
    assert spans["retrieve"].parent.span_id == spans["ask"].context.span_id
    # The reranker put § 63 first, so the answer's source 1 is § 63.
    assert spans["ask"].attributes["paragraf.cited"] == ("311/2001 § 63",)
    assert spans["ask"].attributes["paragraf.answered"] is True
    # Reranking may fall back to another model; answering may not (decision 0012).
    assert fallbacks == {Query: True, Ranking: True, ModelAnswer: False}
