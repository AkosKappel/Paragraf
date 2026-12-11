# Evaluation

`uv run paragraf eval --label baseline` runs every question in `evals/questions.jsonl` through retrieval and writes `evals/results/<date>-<label>.md`. `uv run --env-file .env paragraf eval --answers --label baseline` also runs the answer step and adds the answer metrics.

## Question set

57 hand-written questions: 28 in Slovak, 29 in English, 47 answerable and 10 that the corpus cannot answer. Every answerable question was written from the text of its expected provision, not from what search returns, and spread over all six laws. Each line names the expected provisions as `(law, anchor)` pairs:

```json
{"id": "lc-01", "lang": "en", "question": "...", "expected": [{"law": "311/2001", "anchor": "paragraf-45"}], "answerable": true}
```

Ids are prefixed by law (`lc` Labour Code, `cc` Civil Code, `tl` Trade Licensing Act, `cp` Consumer Protection Act, `ca` Copyright Act, `it` Income Tax Act) and `na` for unanswerable. The unanswerable ones are about laws outside the corpus (traffic, VAT, criminal, family, data protection, building, trademarks). `na-06` asks for the minimum wage amount: the Labour Code mentions the minimum wage many times but never states the amount, so it tests the near miss.

## Metrics

| Metric | Over | Definition |
| --- | --- | --- |
| hit@1, hit@5 | Answerable questions | An expected provision is the first result, or in the top 5 |
| MRR@10 | Answerable questions | Mean of 1 / rank of the first expected provision, 0 if not in the top 10 |
| Refusal accuracy | All questions | Answered when answerable, declined when not |
| Citation precision | Answerable questions that got an answer | Share of cited provisions that are expected |
| Citation recall | Answerable questions | Share of expected provisions that are cited; a refusal counts as 0 |

Each metric is reported for all questions and for Slovak and English separately. The per-question table gives the rank, whether it answered and what it cited, so failures can be read directly.

The answer step gets the same top 8 as `paragraf ask`. Model responses are cached in `evals/cache/<model>/` by a hash of the model and the prompt, and committed, so a rerun with unchanged retrieval and prompt costs no quota and gives the same numbers.

## Results

Retrieval on the 47 answerable questions. Each run's full report is in `evals/results/`.

| Run | Strategy | hit@1 | hit@5 | MRR@10 | hit@5 sk / en |
| --- | --- | --- | --- | --- | --- |
| [2026-12-03 baseline](../../evals/results/2026-12-03-baseline.md) | Vector, one chunk per § | 0.74 | 0.94 | 0.83 | 0.87 / 1.00 |
| [2026-12-11 hybrid](../../evals/results/2026-12-11-hybrid.md) | Vector + keyword (`ts_rank`), RRF | 0.57 | 0.94 | 0.72 | 0.91 / 0.96 |
| [2026-12-11 rerank](../../evals/results/2026-12-11-rerank.md) | Vector top 20, reranked by the LLM | **0.98** | **1.00** | **0.99** | 1.00 / 1.00 |

Hybrid search did worse, mostly on English questions, where keyword search matches nothing. Why, and the variants tried, are in [search](search.md#why-it-is-not-the-default).

The LLM reranker fixed every ranking problem of the baseline, including the two Slovak questions vector search missed in its top 10. The one question not ranked first is `cc-05`, at 2nd ([0009](../decisions/0009-llm-reranker-by-default.md)).

**The set is now near its ceiling.** Its questions were written from the text of each expected provision, so they paraphrase it closely, which suits an LLM judging relevance. Real questions use everyday words, span several §, or nearly match the wrong §. Harder questions come before the next retrieval change.

Slovak questions score lower than English ones, which is unexpected for a Slovak corpus. Two Slovak questions miss the top 10: `tl-06` (notifying a new establishment, a sentence deep inside the long § 17 of the Trade Licensing Act) and `ca-04` (a private copy, § 42 of the Copyright Act, one short sentence). `cc-07` (repair within 30 days) ranks 8th, inside the long § 623 of the Civil Code. Long § point to chunks per odsek (strategy 2); the short § 42 miss points to keyword search (strategy 3).

Answers on all 57 questions, from the top 8 provisions:

| Run | Retrieval | Model | Refusal accuracy | Citation precision | Citation recall |
| --- | --- | --- | --- | --- | --- |
| [2026-12-11 baseline](../../evals/results/2026-12-11-baseline.md) | Vector | `gemini-3.5-flash-lite` | 0.95 | 0.84 | 0.93 |
| [2026-12-11 rerank](../../evals/results/2026-12-11-rerank.md) | Rerank | `gemini-3.5-flash-lite` | **1.00** | 0.85 | **0.99** |

- **All 10 unanswerable questions were refused** in both runs: no invented answers.
- **Baseline: three answerable questions were refused.** `tl-06` and `ca-04` are the two retrieval misses, where refusing was the honest answer. `ca-05` is a model miss: the right § ranked 3rd. With reranking all three are answered and cited correctly.
- **Precision is lowered by extra citations**, mostly a neighbouring § (§ 63 next to § 62 on notice periods) or a transitional provision. Some are fair citations the question set does not list (see the limits below).

## Limits

- Runs locally only: retrieval needs the ingested database, which takes about 90 minutes to build ([0006](../decisions/0006-evals-run-locally.md)). CI checks only that the question set is well formed.
- Expected provisions are whole §. A question answered by one odsek still counts the whole § as the hit.
- One expected provision per question in most cases. Where a second § also answers a question (for example the 14-day withdrawal period in both § 19 and § 20 of the Consumer Protection Act), both are listed, but others may still be missing, which lowers precision unfairly.
- Faithfulness (an LLM judge) and latency and cost are not measured yet. They come with tracing in M4.
