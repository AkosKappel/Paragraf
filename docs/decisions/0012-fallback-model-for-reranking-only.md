# 0012: A fallback model for reranking, not for answers

*Status: Accepted · Date: 2026-12-15*

## Context

The free tier of the default model, `gemini-3.5-flash-lite`, answers 503 or runs out of quota in bursts. A failed rerank already keeps the vector order, but that order puts the right § first far less often (hit@1 0.66 against 0.94 on the 82 questions). A failed answer ends the request. Each Gemini model has its own free quota, so another model under the same key can take over.

## Options

The full eval with `gemini-3.1-flash-lite` as the only model ([report](../../backend/evals/results/2026-12-15-fallback-3.1-flash-lite.md)), against the default ([report](../../backend/evals/results/2026-12-15-language-after.md)):

| | Default 3.5 Flash-Lite | 3.1 Flash-Lite |
| --- | --- | --- |
| hit@1 / hit@5 | 0.94 / 0.97 | 0.94 / 0.97 |
| Refusal accuracy | 0.98 | 0.94 |
| Unanswerable near misses refused | 4 of 4 | **0 of 4** |
| Citation precision / recall | 0.86 / 0.96 | 0.79 / 0.93 |
| Answer language | 0.98 | 1.00 |

- **Fallback for every call:** keeps answering through a spell, but 3.1 Flash-Lite answered all four questions about laws outside the corpus (maternity benefit, child allowance, patents, alimony) with unrelated §. Saying "not found" is the point of the project.
- **No fallback:** simple, but a busy model costs the ranking too.
- **Fallback for reranking only:** ranking is as good as the default's, and the answer step, which must refuse, stays on the model the eval vouches for.

## Decision

`llm.complete` wraps the model in Pydantic AI's `FallbackModel` with `PARAGRAF_FALLBACK_MODELS` (default `google:gemini-3.1-flash-lite`, comma-separated, empty for none). Reranking uses it. Answers call with `fallback=False`, so a failing model means "try again later" (503 in the API). The eval never falls back: its numbers and cache belong to one model.

## Consequences

- When every model fails, the last model's `ModelAPIError` is raised, so callers handle one error type.
- An answer fallback can come back once a model passes the refusal eval, ideally from another provider (Groq, OpenRouter) so it also covers a Google outage.
- **2026-12-22, tested:** Groq's `openai/gpt-oss-120b` on the 14 unanswerable questions, with sources cut to fit its 8,000 tokens a minute. It refused 12. It answered a question about data protection fines from the Consumer Protection Act and one about child allowance with the child tax bonus, so answers still have no fallback.
