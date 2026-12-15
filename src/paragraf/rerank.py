"""LLM reranking of the vector candidates (docs/decisions/0009)."""

import logging

from pydantic import BaseModel, Field
from pydantic_ai.exceptions import ModelAPIError

from paragraf.answer import format_sources
from paragraf.db import Hit
from paragraf.llm import Complete

log = logging.getLogger(__name__)

INSTRUCTIONS = """\
You rank numbered sources from Slovak law by how directly they answer a question.
- Return the numbers of the sources that help answer it, the most useful first.
- Leave out sources that do not help. Judge only by what the sources say."""


class Ranking(BaseModel):
    order: list[int] = Field(description="Numbers of the helpful sources, most useful first")


def build_prompt(question: str, hits: list[Hit], law_names: dict[str, str]) -> str:
    # The first line keeps this prompt distinct from the answer prompt in the eval cache.
    return (
        "Rank these sources for the question.\n\n"
        f"Sources:\n\n{format_sources(hits, law_names)}\n\nQuestion: {question}"
    )


def reorder(order: list[int], hits: list[Hit]) -> list[Hit]:
    """The ranked sources first, the rest after them in their old order, so a sloppy
    ranking (unknown or repeated numbers, sources left out) never loses a candidate."""
    ranked = list(dict.fromkeys(n for n in order if 1 <= n <= len(hits)))
    rest = [n for n in range(1, len(hits) + 1) if n not in ranked]
    return [hits[n - 1] for n in ranked + rest]


def rerank(
    question: str, hits: list[Hit], law_names: dict[str, str], complete: Complete
) -> list[Hit]:
    ranking = complete(build_prompt(question, hits, law_names), Ranking, INSTRUCTIONS)
    return reorder(ranking.order, hits)


def rerank_or_keep(
    question: str, hits: list[Hit], law_names: dict[str, str], complete: Complete
) -> list[Hit]:
    """For live requests: a busy or failing model costs ranking quality, not the request.
    Evals call `rerank` instead, so a failure there stays visible."""
    try:
        return rerank(question, hits, law_names, complete)
    except ModelAPIError as error:
        log.warning("Reranking failed, keeping the vector order: %s", error)
        return hits
