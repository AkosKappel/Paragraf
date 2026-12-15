"""The one place that calls a hosted LLM (docs/decisions/0004, 0008)."""

import os
from typing import Protocol

from pydantic import BaseModel
from pydantic_ai import Agent

DEFAULT_MODEL = "google:gemini-3.5-flash-lite"


class Complete(Protocol):
    """A prompt in, a validated object out. The eval runner passes a cached version."""

    def __call__[T: BaseModel](self, prompt: str, output_type: type[T], instructions: str) -> T: ...


def model_name() -> str:
    return os.environ.get("PARAGRAF_MODEL", DEFAULT_MODEL)


def complete[T: BaseModel](prompt: str, output_type: type[T], instructions: str) -> T:
    # The name labels its spans in traces: ModelAnswer, Ranking.
    agent = Agent(
        model_name(), output_type=output_type, instructions=instructions, name=output_type.__name__
    )
    return agent.run_sync(prompt).output
