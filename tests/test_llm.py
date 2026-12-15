import pytest
from pydantic import BaseModel
from pydantic_ai.exceptions import ModelAPIError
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
