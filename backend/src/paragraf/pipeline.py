"""The query path shared by the CLI and the API, with a trace span per step."""

from functools import partial

from paragraf import db, rerank, retrieval, rewrite
from paragraf.answer import Answer, answer
from paragraf.embed import embed
from paragraf.llm import complete
from paragraf.slovlex import version_url
from paragraf.tracing import tracer

TOP_K = 8  # provisions a search shows
ANSWER_K = 20  # provisions the answer is written from


def retrieve(
    question: str, k: int, strategy: retrieval.Strategy, names: dict[str, str]
) -> list[db.Hit]:
    def reranker(question: str, hits: list[db.Hit]) -> list[db.Hit]:
        with tracer.start_as_current_span("rerank"):
            return rerank.rerank_or_keep(question, hits, names, complete)

    def rewriter(question: str):
        with tracer.start_as_current_span("rewrite") as span:
            text = rewrite.rewrite_or_none(question, complete)
            if text is None:
                return None
            span.set_attribute("paragraf.rewritten", text)
            [vector] = embed([text])
            return vector

    with tracer.start_as_current_span("retrieve") as span:
        span.set_attributes({"paragraf.strategy": strategy, "paragraf.k": k})
        with tracer.start_as_current_span("embed"):
            [vector] = embed([question])
        with db.connect() as conn:
            hits = retrieval.retrieve(conn, question, vector, k, strategy, reranker, rewriter)
        span.set_attribute("paragraf.retrieved", [f"{h.chunk.law} {h.chunk.label}" for h in hits])
        return hits


def ask(
    question: str,
    k: int,
    names: dict[str, str],
    strategy: retrieval.Strategy = retrieval.ANSWER_DEFAULT,
) -> tuple[list[db.Hit], Answer]:
    """Retrieve the top k and answer from them."""
    with tracer.start_as_current_span("ask") as span:
        span.set_attribute("paragraf.question", question)
        hits = retrieve(question, k, strategy, names)
        with tracer.start_as_current_span("answer"):
            # No fallback model for answers: the fallback answered questions the corpus
            # does not cover, and an honest "try again" beats an invented answer (0012).
            result = answer(question, hits, names, partial(complete, fallback=False))
        span.set_attributes(
            {
                "paragraf.answered": bool(result.text),
                "paragraf.cited": [f"{h.chunk.law} {h.chunk.label}" for h in result.citations],
            }
        )
        return hits, result


def source_link(hit: db.Hit) -> str:
    return f"{version_url(hit.chunk.law, hit.chunk.version.isoformat())}#{hit.chunk.anchor}"
