# Decisions

One file per decision that shapes the project, numbered in the order they were made. A decision is never edited to say something else: a later one replaces it and both link to each other.

| # | Decision | Status |
| --- | --- | --- |
| [0001](0001-slov-lex-static-html-pinned-versions.md) | Corpus from Slov-Lex static HTML, pinned to one version per law | Accepted |
| [0002](0002-postgres-with-pgvector.md) | PostgreSQL with pgvector for vector and keyword search | Accepted |
| [0003](0003-local-bge-m3-no-local-llm.md) | bge-m3 embeddings run locally as int8 ONNX; no local LLM | Accepted |
| [0004](0004-free-tier-llms-through-pydantic-ai.md) | Free-tier LLMs through Pydantic AI | Accepted |
| [0005](0005-citations-by-source-number.md) | The model cites sources by number and code checks them | Accepted |
| [0006](0006-evals-run-locally.md) | Evaluation runs locally, not in CI | Accepted |
| [0007](0007-hybrid-search-off-by-default.md) | Hybrid search stays available but off by default | Accepted |
| [0008](0008-flash-lite-as-default-model.md) | Gemini 3.5 Flash-Lite as the default model | Accepted |
| [0009](0009-llm-reranker-by-default.md) | An LLM reranks the vector top 20, by default | Accepted |
| [0010](0010-model-downloaded-into-a-volume.md) | The API image downloads the embedding model into a volume | Accepted |
| [0011](0011-answer-language-named-in-the-prompt.md) | Code detects the question's language and names it in the prompt | Accepted |
| [0012](0012-fallback-model-for-reranking-only.md) | A fallback model for reranking, not for answers | Accepted |
| [0013](0013-sveltekit-prerendered-web-page.md) | The web page is a prerendered SvelteKit app | Accepted |
| [0014](0014-rewrite-the-question-before-searching.md) | Rewrite the question into the statutes' words before searching | Accepted |
| [0015](0015-answer-from-the-top-20-without-reranking.md) | Answer from the top 20 without reranking | Accepted |

New decisions use [_template.md](_template.md).
