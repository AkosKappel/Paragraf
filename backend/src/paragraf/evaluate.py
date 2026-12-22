"""Run the question set and write a dated report (docs/features/evaluation.md)."""

import hashlib
import json
import time
from collections.abc import Callable
from dataclasses import dataclass
from datetime import date
from pathlib import Path
from statistics import mean, median

from pydantic import BaseModel
from pydantic_ai.exceptions import (
    ModelConnectionError,
    ModelRateLimitError,
    ModelServerError,
    ModelTimeoutError,
    ModelUnavailableError,
)

from paragraf import answer, db, judge, language, rerank, retrieval, rewrite
from paragraf.embed import embed
from paragraf.llm import Usage, complete, model_name

QUESTIONS = Path("evals/questions.jsonl")
RESULTS = Path("evals/results")
CACHE = Path("evals/cache")
K = 10  # retrieval depth for MRR; the answer step gets the top `answer_k` of these

# Worth another try: the provider was busy, slow or unreachable, not the request wrong.
TRANSIENT = (
    ModelConnectionError,
    ModelRateLimitError,
    ModelServerError,
    ModelTimeoutError,
    ModelUnavailableError,
)

Key = tuple[str, str]  # (law, anchor)


@dataclass(frozen=True)
class Question:
    id: str
    lang: str
    question: str
    expected: frozenset[Key]
    answerable: bool
    # paraphrase (written from the § text), everyday, multi, near-miss or by-number
    kind: str = "paraphrase"


@dataclass(frozen=True)
class Result:
    question: Question
    rank: int | None  # 1-based rank of the first expected chunk, None if not in the top K
    answered: bool | None = None  # None when answers were not evaluated
    cited: frozenset[Key] = frozenset()
    answer_lang: str | None = None  # detected language of the answer, None if refused
    unsupported: tuple[str, ...] | None = None  # claims the judge rejected, None if not judged


def load_questions(path: Path = QUESTIONS) -> list[Question]:
    questions = []
    for line in path.read_text(encoding="utf-8").splitlines():
        q = json.loads(line)
        expected = frozenset((e["law"], e["anchor"]) for e in q["expected"])
        questions.append(
            Question(
                q["id"],
                q["lang"],
                q["question"],
                expected,
                q["answerable"],
                q.get("kind", "paraphrase"),
            )
        )
    return questions


def key(hit: db.Hit) -> Key:
    return hit.chunk.law, hit.chunk.anchor


def rank(expected: frozenset[Key], retrieved: list[Key]) -> int | None:
    return next((n for n, k in enumerate(retrieved, start=1) if k in expected), None)


def retrieval_metrics(results: list[Result]) -> dict[str, float]:
    ranks = [r.rank for r in results if r.question.answerable]
    return {
        "hit@1": mean(r == 1 for r in ranks),
        "hit@5": mean(r is not None and r <= 5 for r in ranks),
        f"MRR@{K}": mean(1 / r if r else 0 for r in ranks),
    }


def answer_metrics(results: list[Result]) -> dict[str, float]:
    """Refusal accuracy over all questions. Precision over answered answerable questions,
    recall over all answerable ones (a refusal there counts as recall 0)."""
    answerable = [r for r in results if r.question.answerable]
    answered = [r for r in answerable if r.answered]
    return {
        "refusal accuracy": mean(r.answered == r.question.answerable for r in results),
        "citation precision": mean(
            len(r.cited & r.question.expected) / len(r.cited) for r in answered
        )
        if answered
        else 0.0,
        "citation recall": mean(
            len(r.cited & r.question.expected) / len(r.question.expected) for r in answerable
        ),
        # Over every answered question, including wrongly answered unanswerable ones.
        "answer language": mean(r.answer_lang == r.question.lang for r in replied)
        if (replied := [r for r in results if r.answered])
        else 0.0,
    } | (
        {"faithfulness": mean(not r.unsupported for r in judged)}
        if (judged := [r for r in results if r.unsupported is not None])
        else {}
    )


Call = tuple[str, Usage | None]  # output type name, usage if it was recorded


def cached_complete[T: BaseModel](
    prompt: str,
    output_type: type[T],
    instructions: str,
    cache: Path = CACHE,
    name: str | None = None,
) -> tuple[T, Usage | None]:
    """Model responses are cached by model and prompt, so reruns cost no quota. Each task's
    prompt is distinct (answer and rerank prompts start differently), so the key needs no
    task name, and the cache of earlier runs stays valid. A cached response keeps the tokens
    and time of the call that made it; responses cached before 2026-12-16 have none. An empty
    `cache` folder measures the current setup with fresh calls, and resumes after a failure."""
    model = name or model_name()
    digest = hashlib.sha256(f"{model}\n{prompt}".encode()).hexdigest()[:16]
    path = cache / model.replace(":", "-").replace("/", "-") / f"{digest}.json"
    if path.exists():
        data = json.loads(path.read_text(encoding="utf-8"))
        if "usage" not in data:
            return output_type.model_validate(data), None
        return output_type.model_validate(data["output"]), Usage(**data["usage"])
    usages: list[Usage] = []
    output = _complete_with_retries(prompt, output_type, instructions, usages.append, model)
    usage = usages[0] if usages else None
    record = {"output": output.model_dump(), "usage": usage and vars(usage)}
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(record, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return output, usage


def _complete_with_retries[T: BaseModel](
    prompt: str,
    output_type: type[T],
    instructions: str,
    on_usage: Callable[[Usage], None],
    name: str,
    attempts: int = 5,
) -> T:
    """Free tiers answer 503, 504 or 429 in bursts. Waits 15, 30, 60 and 120 s between tries;
    the last failure propagates, and cached answers make the next run resume."""
    for attempt in range(attempts):
        try:
            return complete(
                prompt,
                output_type,
                instructions,
                False,
                busy_waits=(),
                on_usage=on_usage,
                name=name,
            )
        except TRANSIENT:
            if attempt == attempts - 1:
                raise
            time.sleep(15 * 2**attempt)
    raise AssertionError("unreachable")


def run(
    label: str,
    law_names: dict[str, str],
    strategy: retrieval.Strategy,
    answer_k: int | None = None,
    cache: Path = CACHE,
    judged: bool = False,
) -> Path:
    """Evaluate retrieval, and answers too when `answer_k` is given, checked by the judge
    when `judged`; return the report path."""
    questions = load_questions()
    vectors = embed(q.question for q in questions)
    calls: list[Call] = []

    def recorded[T: BaseModel](prompt: str, output_type: type[T], instructions: str) -> T:
        output, usage = cached_complete(prompt, output_type, instructions, cache)
        calls.append((output_type.__name__, usage))
        return output

    def judging[T: BaseModel](prompt: str, output_type: type[T], instructions: str) -> T:
        output, usage = cached_complete(prompt, output_type, instructions, cache, judge.MODEL)
        calls.append((output_type.__name__, usage))
        return output

    def reranker(question: str, hits: list[db.Hit]) -> list[db.Hit]:
        return rerank.rerank(question, hits, law_names, recorded)

    def rewriter(question: str):
        [vector] = embed([rewrite.rewrite(question, recorded)])
        return vector

    with db.connect() as conn:
        all_hits = [
            retrieval.retrieve(
                conn, q.question, v, max(K, answer_k or 0), strategy, reranker, rewriter
            )
            for q, v in zip(questions, vectors, strict=True)
        ]

    results = []
    for q, hits in zip(questions, all_hits, strict=True):
        result = Result(q, rank(q.expected, [key(h) for h in hits[:K]]))
        if answer_k:
            top = hits[:answer_k]
            reply = answer.answer(q.question, top, law_names, recorded)
            cited = frozenset(key(h) for h in reply.citations)
            lang = language.detect(reply.text) if reply.text else None
            unsupported = None
            if judged and reply.text:
                unsupported = tuple(judge.judge(q.question, reply, top, law_names, judging))
            result = Result(q, result.rank, bool(reply.text), cited, lang, unsupported)
        results.append(result)

    model = model_name() if answer_k else None
    path = RESULTS / f"{date.today()}-{label}.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(report(label, results, strategy, model, answer_k, calls), encoding="utf-8")
    return path


def report(
    label: str,
    results: list[Result],
    strategy: str,
    model: str | None,
    answer_k: int | None,
    calls: list[Call] = (),
) -> str:
    groups = {"all": results} | {
        lang: [r for r in results if r.question.lang == lang] for lang in ("sk", "en")
    }
    # Unanswerable questions alone give no retrieval or recall numbers, so a kind
    # becomes a column only if it has an answerable question.
    for kind in dict.fromkeys(r.question.kind for r in results):
        members = [r for r in results if r.question.kind == kind]
        if any(r.question.answerable for r in members):
            groups[kind] = members
    n_answerable = sum(r.question.answerable for r in results)
    lines = [
        f"# Eval run: {label}",
        "",
        f"Date {date.today()}. {len(results)} questions, {n_answerable} answerable."
        f" Retrieval `{strategy}`, depth {K}."
        + (f" Answers by `{model}` from the top {answer_k}." if model else ""),
        "",
        "## Retrieval (answerable questions)",
        "",
        *_table(groups, retrieval_metrics),
    ]
    if model:
        lines += ["", "## Answers", "", *_table(groups, answer_metrics)]
    if calls:
        lines += ["", "## LLM calls", "", *_cost_table(calls)]
    lines += [
        "",
        "## Per question",
        "",
        "| Question | Lang | Kind | Rank | Answered | Cited |",
        "| --- | --- | --- | --- | --- | --- |",
    ]
    for r in results:
        q = r.question
        answered = "" if r.answered is None else ("yes" if r.answered else "no")
        cited = ", ".join(f"{law} {anchor}" for law, anchor in sorted(r.cited))
        expected = "n/a" if not q.answerable else (r.rank or f">{K}")
        lines.append(f"| {q.id} | {q.lang} | {q.kind} | {expected} | {answered} | {cited} |")
    if rejected := [r for r in results if r.unsupported]:
        lines += ["", f"## Claims rejected by the judge (`{judge.MODEL}`)", ""]
        lines += [f"- {r.question.id}: {claim}" for r in rejected for claim in r.unsupported]
    return "\n".join(lines) + "\n"


def _cost_table(calls: list[Call]) -> list[str]:
    """Tokens and seconds per call, from the calls whose usage was recorded."""
    rows = [
        "| Call | Calls | Measured | Input tokens | Output tokens"
        " | Seconds, median | Seconds, max |",
        "| --- | --- | --- | --- | --- | --- | --- |",
    ]
    for name in dict.fromkeys(name for name, _ in calls):
        all_calls = [usage for n, usage in calls if n == name]
        measured = [u for u in all_calls if u]
        cells = ["", "", "", ""]
        if measured:
            cells = [
                f"{mean(u.input_tokens for u in measured):,.0f}",
                f"{mean(u.output_tokens for u in measured):,.0f}",
                f"{median(u.seconds for u in measured):.1f}",
                f"{max(u.seconds for u in measured):.1f}",
            ]
        rows.append(f"| {name} | {len(all_calls)} | {len(measured)} | " + " | ".join(cells) + " |")
    if any(usage is None for _, usage in calls):
        rows += ["", "Responses cached before 2026-12-16 have no recorded tokens or time."]
    return rows


def _table(groups: dict[str, list[Result]], metrics: Callable) -> list[str]:
    values = {name: metrics(results) for name, results in groups.items()}
    names = list(values["all"])
    rows = [
        "| | " + " | ".join(groups) + " |",
        "| --- |" + " --- |" * len(groups),
    ]
    for m in names:
        cells = [f"{values[g][m]:.2f}" if m in values[g] else "n/a" for g in groups]
        rows.append(f"| {m} | " + " | ".join(cells) + " |")
    return rows
