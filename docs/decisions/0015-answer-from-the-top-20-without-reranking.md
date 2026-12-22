# 0015: Answer from the top 20 without reranking

*Status: Accepted · Date: 2026-12-22*

## Context

A question cost three free-tier requests: rewrite ([0014](0014-rewrite-the-question-before-searching.md)), rerank ([0009](0009-llm-reranker-by-default.md)) and answer. The rerank call is the largest: it reads 20 § (15,000 tokens) to pick the 8 the answer is written from. Since the rewrite, every expected § of the eval set is among those 20, so the answering model could read them itself.

## Options

Both measured on all 98 questions on 2026-12-22 ([with reranking](../../backend/evals/results/2026-12-22-judge-rerank.md), [without](../../backend/evals/results/2026-12-22-judge-no-rerank.md)):

| | Rerank, answer from 8 | Answer from 20 |
| --- | --- | --- |
| Refusal accuracy | 1.00 | 0.98 |
| Unanswerable questions refused | 14 of 14 | 14 of 14 |
| Citation precision / recall | 0.81 / 0.96 | 0.84 / 0.96 |
| Answer language | 0.98 | 0.98 |
| Faithfulness (LLM judge) | 0.90 | 0.91 |
| Model calls | 3 | 2 |
| Input tokens | about 22,000 | about 15,000 |

The two questions behind the refusal difference: `tl-06` is answered only with reranking. `ev-22` too, but the judge rejects that answer, because the corpus does not hold the list of trades it needs. The other differences are within the noise between two runs.

## Decision

`ask` and the web page answer from the 20 interleaved candidates (strategy `rewrite`). `search` keeps reranking: people read its order, and the right § is first for 0.94 of the questions with it and 0.67 without.

## Consequences

- One request and about 7,000 input tokens less per question. The default daily cap goes from 150 back to 200 questions (400 of the 500 daily requests).
- `tl-06` (a sentence deep inside a long §) is refused again.
- The answer no longer depends on the rerank call, its fallback included.
- `eval` measures what `ask` does. For the ranking of `search`, run it with `--retrieval rerank`.
