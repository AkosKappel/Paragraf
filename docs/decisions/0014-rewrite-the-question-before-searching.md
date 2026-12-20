# 0014: Rewrite the question into the statutes' words before searching

*Status: Accepted · Date: 2026-12-20*

## Context

Questions in everyday wording were the weak spot of retrieval. The reranker ([0009](0009-llm-reranker-by-default.md)) can only reorder the vector top 20, and for 6 of 26 everyday questions the expected § was not among them: "I lent a friend money five years ago" never reaches limitation periods (premlčanie), "my grandmother gave me 10,000 euros" never reaches the § that keeps gifts out of income tax. The question's words and the statute's words are too far apart for the embedding.

The everyday kind had 10 questions, too few to compare fixes, so 16 more were added first (98 questions in all), each expected § read from the law text.

## Options

Vector recall@20 on the 84 answerable questions, measured before any answer run:

| Candidates | paraphrase (47) | everyday (26) | multi (6) | by-number (4) |
| --- | --- | --- | --- | --- |
| Vector top 20 (before) | 47 | 20 | 6 | 4 |
| Vector top 50 | 47 | 22 | 6 | 4 |
| The LLM's rewrite only, top 20 | 46 | 25 | 6 | 3 |
| Both lists fused by RRF, top 20 | 47 | 24 | 6 | 4 |
| **Both lists interleaved, top 20** | **47** | **26** | **6** | **4** |

- **More candidates:** 50 reach only two more everyday questions; four § sit at rank 67 to beyond 100. The rerank prompt would grow from 16,000 to about 40,000 tokens.
- **Rewrite only:** finds the everyday § but loses a paraphrase and a by-number question, whose own words were already right.
- **Interleaving:** the rewrite's and the question's results taken in turn, repeats dropped. The reranker still reads 20 §.

## Decision

Before searching, one LLM call rewrites the question into Slovak legal terms (`rewrite.py`). The rewrite's vector top 20 and the question's are interleaved into the 20 rerank candidates. The rewrite can fall back to the second model like reranking; when every model fails, the question's own results are the candidates.

Answers on all 98 questions ([before](../../backend/evals/results/2026-12-20-rewrite-before.md), [after](../../backend/evals/results/2026-12-20-rewrite-after.md)):

| | hit@1 | hit@5 | Refusal accuracy | Citation precision | Citation recall |
| --- | --- | --- | --- | --- | --- |
| Before, all | 0.89 | 0.93 | 0.94 | 0.84 | 0.92 |
| **After, all** | **0.95** | **1.00** | **0.99** | 0.84 | **0.97** |
| Before, everyday | 0.69 | 0.77 | 0.77 | 0.80 | 0.75 |
| **After, everyday** | **0.92** | **1.00** | **0.96** | 0.78 | **0.94** |

## Consequences

- A question costs three free-tier requests instead of two. The rewrite is small (about 160 input and 40 output tokens, 0.9 s at the median). The default daily cap drops from 200 to 150 questions to stay under 500 requests a day.
- Two multi-provision questions now rank their second expected § first (hit@1 on that kind 1.00 to 0.67); both are still cited, and `mp-05` now cites the § 15 it missed before.
- `ev-22` (repairing bicycles as a trade) finds its § third but is refused: which trades are free is listed in the Trade Licensing Act's annexes, which the corpus does not hold.
- The MCP `search_law` tool stays without the rewrite: the calling agent can phrase its own query.
