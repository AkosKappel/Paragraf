"""An LLM judge of answers for the eval: is every claim backed by the cited sources?"""

from pydantic import BaseModel, Field

from paragraf.answer import Answer, format_source
from paragraf.db import Hit
from paragraf.llm import DEFAULT_FALLBACK, Complete

# Not the model that wrote the answer, and its free-tier quota is separate.
MODEL = DEFAULT_FALLBACK

INSTRUCTIONS = """\
You check whether an answer about Slovak law is backed by the numbered sources it cites.
- Go through the claims of the answer one by one. A claim is backed when the cited sources
  state it or it follows directly from them. Translation and paraphrase are fine.
- List every claim that the sources contradict or do not contain: a wrong number, period,
  condition or exception counts, and so does a true statement the sources do not make.
- Judge only by the sources, not by what you know about the law."""


class Verdict(BaseModel):
    unsupported: list[str] = Field(
        description="The claims the sources do not back, each with a short reason; empty if none"
    )


def build_prompt(question: str, answer: Answer, hits: list[Hit], law_names: dict[str, str]) -> str:
    """The cited sources keep the numbers that the answer's [n] markers use."""
    sources = "\n\n".join(
        format_source(n, hit, law_names)
        for n, hit in enumerate(hits, start=1)
        if hit in answer.citations
    )
    return (
        "Check this answer against its sources.\n\n"
        f"Sources:\n\n{sources}\n\nQuestion: {question}\n\nAnswer: {answer.text}"
    )


def judge(
    question: str, answer: Answer, hits: list[Hit], law_names: dict[str, str], complete: Complete
) -> list[str]:
    return complete(
        build_prompt(question, answer, hits, law_names), Verdict, INSTRUCTIONS
    ).unsupported
