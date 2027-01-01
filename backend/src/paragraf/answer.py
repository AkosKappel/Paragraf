"""Answer a question from retrieved provisions, citing them by number (docs/decisions/0005)."""

import re
from dataclasses import dataclass

from pydantic import BaseModel, Field

from paragraf import language
from paragraf.db import Hit
from paragraf.llm import Complete

INSTRUCTIONS = """\
You answer questions about Slovak law using only the numbered sources given with the question.
- Write the answer in the language named after the question.
- Put the number of the source behind every claim, like [2]. Cite only sources you used.
- If the sources do not answer the question, set supported to false and leave answer empty.
  Do not use knowledge from outside the sources.
- Be brief: a few sentences, no legal advice beyond what the sources say."""


MARKER = re.compile(r"\[(\d+(?:\s*,\s*\d+)*)\]")  # [2] or [2, 5]


class ModelAnswer(BaseModel):
    supported: bool = Field(description="Whether the sources answer the question")
    answer: str = Field(description="The answer with [n] markers, empty when not supported")
    sources: list[int] = Field(description="Numbers of the sources the answer relies on")


@dataclass(frozen=True)
class Answer:
    text: str  # empty when the sources do not cover the question
    citations: list[Hit]


def format_source(n: int, hit: Hit, law_names: dict[str, str]) -> str:
    c = hit.chunk
    heading = f" {c.heading}" if c.heading else ""
    return f"[{n}] {law_names.get(c.law, c.law)} ({c.law}), {c.label}{heading}\n{c.text}"


def format_sources(hits: list[Hit], law_names: dict[str, str]) -> str:
    return "\n\n".join(format_source(n, h, law_names) for n, h in enumerate(hits, start=1))


def resolve(output: ModelAnswer, hits: list[Hit]) -> Answer:
    """Keep only citations of sources the model was given; none left means not found. The model
    sometimes lists its sources but leaves the [n] markers out of the text. The answer then ends
    with one marker for all of them, so that it always links to what it rests on."""
    cited = sorted({n for n in output.sources if 1 <= n <= len(hits)})
    if not output.supported or not output.answer.strip() or not cited:
        return Answer("", [])
    text = output.answer.strip()
    marked = {int(n) for marker in MARKER.findall(text) for n in marker.split(",")}
    if marked.isdisjoint(cited):
        text += f" [{', '.join(map(str, cited))}]"
    return Answer(text, [hits[n - 1] for n in cited])


def build_prompt(question: str, hits: list[Hit], law_names: dict[str, str]) -> str:
    # Told only "the language of the question", the model answers in the language of the
    # pages of Slovak sources; a named language works (docs/features/answers.md).
    name = language.NAMES[language.detect(question)]
    return (
        f"Sources:\n\n{format_sources(hits, law_names)}\n\nQuestion: {question}\n\n"
        f"Write the answer in {name}."
    )


def answer(question: str, hits: list[Hit], law_names: dict[str, str], complete: Complete) -> Answer:
    if not hits:
        return Answer("", [])
    prompt = build_prompt(question, hits, law_names)
    return resolve(complete(prompt, ModelAnswer, INSTRUCTIONS), hits)
