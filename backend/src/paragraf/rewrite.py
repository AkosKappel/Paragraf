"""Rewriting a question into the words of the statutes before searching (docs/decisions/0014)."""

import logging

from pydantic import BaseModel, Field
from pydantic_ai.exceptions import ModelAPIError

from paragraf.llm import Complete

log = logging.getLogger(__name__)

INSTRUCTIONS = (
    "You turn a question about Slovak law into a search query over the text of Slovak statutes.\n"
    "- Write in Slovak, in the terms a statute would use for the situation,"
    " not the asker's everyday words.\n"
    "- Name the legal institutes, rights and duties the answer depends on."
    " One or two sentences.\n"
    "- Do not answer the question."
)


class Query(BaseModel):
    text: str = Field(description="The search query in Slovak legal language")


def build_prompt(question: str) -> str:
    # The first line keeps this prompt distinct from the others in the eval cache.
    return f"Rewrite this question as a search query.\n\nQuestion: {question}"


def rewrite(question: str, complete: Complete) -> str:
    return complete(build_prompt(question), Query, INSTRUCTIONS).text


def rewrite_or_none(question: str, complete: Complete) -> str | None:
    """For live requests: without the rewrite, the question's own search still runs."""
    try:
        return rewrite(question, complete)
    except ModelAPIError as error:
        log.warning("Rewriting failed, searching with the question only: %s", error)
        return None
