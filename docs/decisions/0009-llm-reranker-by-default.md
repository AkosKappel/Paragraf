# 0009: An LLM reranks the vector top 20, by default

*Status: Accepted · Date: 2026-12-11*

## Context

Vector search finds every expected § in its top 20 on the eval set (recall@20 1.00), but ranks it first only 74 % of the time. Hybrid search did not fix the order ([0007](0007-hybrid-search-off-by-default.md)). The answer step reads the top 8, and the three questions it wrongly refused were all ranking problems.

## Options

- **Local cross-encoder (`bge-reranker-v2-m3`, int8 ONNX):** no API and no quota, the reranker built for bge-m3. It took 145 to 200 seconds per question on the home server's CPU, which rules it out.
- **Hosted reranking API (Cohere, Jina, Voyage):** fast and built for the job, but another account and key, free tiers measured in trial credits, and unclear Slovak quality.
- **The answering LLM reranks:** one more call to the model already in use (`gemini-3.5-flash-lite`), about 13,000 tokens and 2 to 5 seconds per question, no new dependency.
- **No reranker, give the answer step the top 20:** one call instead of two, but every answer reads 2.5 times more text, and retrieval metrics would not improve.

## Decision

The LLM reranks the vector top 20, and `rerank` is the default strategy. Vector and hybrid stay available.

| Strategy | hit@1 | MRR@10 | Refusal accuracy | Citation precision | Citation recall |
| --- | --- | --- | --- | --- | --- |
| vector | 0.74 | 0.83 | 0.95 | 0.84 | 0.93 |
| rerank | 0.98 | 0.99 | 1.00 | 0.85 | 0.99 |

## Consequences

- Every question costs two free-tier requests and 2 to 5 seconds more. The CLI needs the API key for search too, unless `--retrieval vector`.
- An LLM failure now fails retrieval as well. The API (M4) should fall back to vector order when the reranker fails.
- The eval set is near its ceiling. Its questions were written from each provision's text, which favours an LLM judging relevance. Harder questions (everyday wording, answers spread over several §, near misses) are needed before the next retrieval change can be measured.
- Answering from the top 20 without reranking is still unmeasured and is the cheaper alternative to compare.
