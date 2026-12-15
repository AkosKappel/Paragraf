from pytest import approx

from paragraf.evaluate import (
    Question,
    Result,
    answer_metrics,
    load_questions,
    rank,
    retrieval_metrics,
)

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
