# 0007: Hybrid search stays available but off by default

*Status: Accepted · Date: 2026-12-11*

## Context

The spec expected hybrid search (keyword plus vector, merged with reciprocal rank fusion) to help Slovak questions, which scored lower than English ones in the baseline. It was built on Postgres full-text search ([0002](0002-postgres-with-pgvector.md)) and measured on the eval set.

## Options

- **Make hybrid the default:** it rescues two Slovak questions that vector search misses, but lowers hit@1 from 0.74 to 0.57 and MRR from 0.83 to 0.72.
- **Tune it until it wins:** BM25, prefix stemming and lower keyword weights were tried in scratch runs. The best reached hit@5 0.98 but hit@1 0.64. Tuning further on 47 questions would fit the eval set, not the problem.
- **Keep vector as the default and hybrid as an option:** the comparison stays reproducible with `--retrieval hybrid`, at the cost of one generated column, one index and about 40 lines.
- **Remove hybrid:** the least code, but the result could no longer be rerun.

## Decision

Vector search is the default. Hybrid stays behind `--retrieval hybrid`. The next retrieval step is a reranker over the vector top 20, where every expected § already is (recall@20 1.00).

## Consequences

- The README results table keeps the hybrid row, a measured negative result.
- Keyword search for English questions would need the question translated to Slovak first. Revisit if a cheap translation step or a reranker leaves Slovak questions behind.
- Questions that name a § ("§ 62 Zákonníka práce") need exact lookup, not keyword ranking. That comes as a tool in M4.
