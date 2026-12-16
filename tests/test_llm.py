import pytest
from pydantic import BaseModel
from pydantic_ai.exceptions import ModelAPIError, ModelUnavailableError
from pydantic_ai.models.function import FunctionModel
from pydantic_ai.models.test import TestModel

from paragraf import llm


class Out(BaseModel):
    text: str


def failing(name: str) -> FunctionModel:
    def call(messages, info):
        raise ModelAPIError(name, f"503, {name} busy")

    return FunctionModel(call)


def use(monkeypatch, primary, *fallbacks):
    monkeypatch.setattr(llm.time, "sleep", lambda seconds: None)
    monkeypatch.setattr(llm, "model_name", lambda: primary)
    monkeypatch.setattr(llm, "fallback_names", lambda: list(fallbacks))


def test_falls_back_when_the_model_fails(monkeypatch):
    use(monkeypatch, failing("primary"), TestModel(custom_output_args={"text": "from fallback"}))

    assert llm.complete("q", Out, "i").text == "from fallback"


def test_all_failing_raises_the_last_error(monkeypatch):
    use(monkeypatch, failing("primary"), failing("fallback"))

    with pytest.raises(ModelAPIError, match="fallback"):
        llm.complete("q", Out, "i")


def test_no_fallback_when_disabled(monkeypatch):
    use(monkeypatch, failing("primary"), TestModel())

    with pytest.raises(ModelAPIError, match="primary"):
        llm.complete("q", Out, "i", fallback=False)


def test_fallback_names(monkeypatch):
    monkeypatch.setenv("PARAGRAF_FALLBACK_MODELS", " groq:a , google:b ,")
    assert llm.fallback_names() == ["groq:a", "google:b"]
    monkeypatch.setenv("PARAGRAF_FALLBACK_MODELS", "")
    assert llm.fallback_names() == []


def test_retries_a_busy_model(monkeypatch):
    use(monkeypatch, TestModel())
    replies = iter([ModelUnavailableError("m", "503 busy"), Out(text="after a wait")])

    def run(agent, prompt, on_usage):
        reply = next(replies)
        if isinstance(reply, Exception):
            raise reply
        return reply

    monkeypatch.setattr(llm, "_run", run)

    assert llm.complete("q", Out, "i").text == "after a wait"


def test_gives_up_when_still_busy(monkeypatch):
    calls = []

    def busy(messages, info):
        calls.append(1)
        raise ModelUnavailableError("primary", "503 busy")

    use(monkeypatch, FunctionModel(busy))

    with pytest.raises(ModelUnavailableError):
        llm.complete("q", Out, "i", busy_waits=(1, 1))
    assert len(calls) == 3


def test_reports_tokens_and_time(monkeypatch):
    use(monkeypatch, TestModel(custom_output_args={"text": "hi"}))
    usages = []

    llm.complete("q", Out, "i", on_usage=usages.append)

    assert len(usages) == 1
    assert usages[0].input_tokens > 0 and usages[0].output_tokens > 0
    assert usages[0].seconds >= 0
