"""The one place that calls a hosted LLM (docs/decisions/0004, 0008, 0012)."""

import os
import time
from collections.abc import Callable
from dataclasses import dataclass
from typing import Protocol

from pydantic import BaseModel
from pydantic_ai import Agent, FallbackExceptionGroup
from pydantic_ai.exceptions import ModelUnavailableError
from pydantic_ai.models import Model
from pydantic_ai.models.fallback import FallbackModel

DEFAULT_MODEL = "google:gemini-3.5-flash-lite"
# Another Gemini model has its own free-tier quota, so it covers a busy or exhausted
# default without a second account. It ranks as well as the default but refuses less
# reliably, so only reranking uses it (docs/decisions/0012).
DEFAULT_FALLBACK = "google:gemini-3.1-flash-lite"
# Free tiers answer 503 "high demand" in short spikes; a person waits a few seconds more.
BUSY_WAITS = (2, 5)
# Answers take 5 to 20 seconds. The library would wait 10 minutes, long after nginx gave up (120 s).
TIMEOUT = 30


@dataclass(frozen=True)
class Usage:
    input_tokens: int
    output_tokens: int
    seconds: float  # the successful run only, not busy waits


class Complete(Protocol):
    """A prompt in, a validated object out. The eval runner passes a cached version."""

    def __call__[T: BaseModel](self, prompt: str, output_type: type[T], instructions: str) -> T: ...


def model_name() -> str:
    return os.environ.get("PARAGRAF_MODEL", DEFAULT_MODEL)


def fallback_names() -> list[str]:
    """PARAGRAF_FALLBACK_MODELS: comma-separated model strings, tried in order; empty for none."""
    value = os.environ.get("PARAGRAF_FALLBACK_MODELS", DEFAULT_FALLBACK)
    return [name.strip() for name in value.split(",") if name.strip()]


def complete[T: BaseModel](
    prompt: str,
    output_type: type[T],
    instructions: str,
    fallback: bool = True,
    busy_waits: tuple[float, ...] = BUSY_WAITS,
    on_usage: Callable[[Usage], None] | None = None,
    name: str | None = None,
) -> T:
    """Asks the model, then each fallback in turn when a call fails with a provider error,
    and tries again after each of `busy_waits` seconds while every model is busy. The eval
    passes fallback=False and no waits: its numbers and cache belong to one model, and it
    has its own, longer retries."""
    model: Model | str = name or model_name()
    if fallback and (fallbacks := fallback_names()):
        model = FallbackModel(model, *fallbacks)
    # The name labels its spans in traces: ModelAnswer, Ranking.
    agent = Agent(
        model, output_type=output_type, instructions=instructions, name=output_type.__name__
    )
    for wait in busy_waits:
        try:
            return _run(agent, prompt, on_usage)
        except ModelUnavailableError:
            time.sleep(wait)
    return _run(agent, prompt, on_usage)


def _run[T](agent: Agent[None, T], prompt: str, on_usage: Callable[[Usage], None] | None) -> T:
    start = time.perf_counter()
    try:
        result = agent.run_sync(prompt, model_settings={"timeout": TIMEOUT})
    except FallbackExceptionGroup as group:
        # Callers handle one ModelAPIError; the last model's error says why nothing answered.
        raise group.exceptions[-1] from group
    if on_usage:
        seconds = round(time.perf_counter() - start, 2)
        on_usage(Usage(result.usage.input_tokens, result.usage.output_tokens, seconds))
    return result.output
