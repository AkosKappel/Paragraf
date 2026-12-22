import pytest
from pydantic import BaseModel
from pydantic_ai.exceptions import ModelAPIError, ModelTimeoutError
from pytest import approx

from paragraf import evaluate
from paragraf.evaluate import (
    Question,
    Result,
    answer_metrics,
    cached_complete,
    load_questions,
    rank,
    report,
    retrieval_metrics,
)
from paragraf.llm import Usage

A, B, C = ("311/2001", "paragraf-45"), ("311/2001", "paragraf-62"), ("40/1964", "paragraf-7")


def question(expected=(A,), answerable=True, lang="en"):
    return Question("q", lang, "?", frozenset(expected), answerable)


def test_rank_is_first_expected_position():
    assert rank(frozenset({B, C}), [A, C, B]) == 2
    assert rank(frozenset({B}), [A, C]) is None


def test_retrieval_metrics_ignore_unanswerable():
    results = [
        Result(question(), 1),
        Result(question(), 4),
        Result(question(), None),
        Result(question((), answerable=False), None),
    ]

    metrics = retrieval_metrics(results)

    assert metrics["hit@1"] == approx(1 / 3)
    assert metrics["hit@5"] == approx(2 / 3)
    assert metrics["MRR@10"] == approx((1 + 1 / 4) / 3)


def test_answer_metrics():
    results = [
        Result(question((A, B)), 1, answered=True, cited=frozenset({A, C})),  # p 1/2, r 1/2
        Result(question(), 1, answered=False),  # wrong refusal, r 0
        Result(question((), answerable=False), None, answered=False),  # right refusal
        Result(question((), answerable=False), None, answered=True, cited=frozenset({C})),
    ]

    metrics = answer_metrics(results)

    assert metrics["refusal accuracy"] == approx(2 / 4)
    assert metrics["citation precision"] == approx(1 / 2)
    assert metrics["citation recall"] == approx(1 / 4)


def test_question_set_is_well_formed():
    questions = load_questions()

    assert len({q.id for q in questions}) == len(questions)
    assert all(q.lang in ("sk", "en") for q in questions)
    assert all(bool(q.expected) == q.answerable for q in questions)
    kinds = {"paraphrase", "everyday", "multi", "near-miss", "by-number"}
    assert all(q.kind in kinds for q in questions)


def test_answer_language_counts_answered_questions_only():
    results = [
        Result(question(lang="en"), 1, answered=True, cited=frozenset({A}), answer_lang="en"),
        Result(question(lang="en"), 1, answered=True, cited=frozenset({A}), answer_lang="sk"),
        Result(question(lang="sk"), 1, answered=False),
    ]

    assert answer_metrics(results)["answer language"] == approx(1 / 2)


def test_faithfulness_counts_judged_answers_only():
    results = [
        Result(question(), 1, answered=True, cited=frozenset({A}), unsupported=()),
        Result(question(), 1, answered=True, cited=frozenset({A}), unsupported=("wrong period",)),
        Result(question(), 1, answered=False),
    ]

    assert answer_metrics(results)["faithfulness"] == approx(1 / 2)
    assert "faithfulness" not in answer_metrics(results[2:])

    slovak = Result(question(lang="sk"), 1, answered=False)  # a group without judged answers
    text = report("t", [*results, slovak], "rerank", "m", 8)
    assert "| faithfulness | 0.50 | n/a | 0.50 | 0.50 |" in text
    assert "- q: wrong period" in text


class Out(BaseModel):
    text: str


def test_cache_keeps_usage_and_reads_old_entries(monkeypatch, tmp_path):
    monkeypatch.setattr(evaluate, "model_name", lambda: "test:model")
    asked = []

    def complete(prompt, output_type, instructions, fallback, busy_waits, on_usage, name):
        asked.append(prompt)
        on_usage(Usage(100, 7, 1.5))
        return output_type(text="fresh")

    monkeypatch.setattr(evaluate, "complete", complete)

    assert cached_complete("p", Out, "i", tmp_path) == (Out(text="fresh"), Usage(100, 7, 1.5))
    assert cached_complete("p", Out, "i", tmp_path) == (Out(text="fresh"), Usage(100, 7, 1.5))
    assert asked == ["p"]

    (cached,) = tmp_path.rglob("*.json")
    cached.write_text('{"text": "old"}', encoding="utf-8")
    assert cached_complete("p", Out, "i", tmp_path) == (Out(text="old"), None)

    other = tmp_path / "measure"
    assert cached_complete("p", Out, "i", other) == (Out(text="fresh"), Usage(100, 7, 1.5))
    assert cached.read_text(encoding="utf-8") == '{"text": "old"}'


def test_report_shows_llm_calls():
    calls = [
        ("Ranking", Usage(8000, 20, 2.0)),
        ("Ranking", Usage(6000, 10, 4.0)),
        ("Ranking", None),
    ]

    text = results = [Result(question(), 1), Result(question(lang="sk"), 2)]
    text = report("t", results, "rerank", None, None, calls)

    assert "| Ranking | 3 | 2 | 7,000 | 15 | 3.0 | 4.0 |" in text
    assert "have no recorded tokens" in text


def test_eval_retries_transient_failures_only(monkeypatch, tmp_path):
    monkeypatch.setattr(evaluate, "model_name", lambda: "test:model")
    monkeypatch.setattr(evaluate.time, "sleep", lambda seconds: None)
    failures = [ModelTimeoutError("m", "slow"), ModelAPIError("m", "bad request")]

    def complete(*args, **kwargs):
        raise failures.pop(0)

    monkeypatch.setattr(evaluate, "complete", complete)

    with pytest.raises(ModelAPIError, match="bad request"):
        cached_complete("p", Out, "i", tmp_path)
    assert failures == []
