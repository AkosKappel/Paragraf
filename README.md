# Paragraf

[![CI](https://github.com/AkosKappel/Paragraf/actions/workflows/ci.yml/badge.svg)](https://github.com/AkosKappel/Paragraf/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

Paragraf answers questions about Slovak law, in Slovak or English, and cites the exact provision for every claim. When the laws it knows do not cover a question, it says so instead of guessing.

**Try it: [paragraf.akoskappel.dev](https://paragraf.akoskappel.dev)** (English) or [in Slovak](https://paragraf.akoskappel.dev/sk/). The demo runs on free model tiers, so it allows a limited number of questions per hour and per day.

It is a retrieval-augmented generation (RAG) project built around evaluation: every change to search or prompting is measured against a hand-written question set, and the numbers decide what stays, including the changes that made things worse.

![The answer to "How long can a probation period be?" with numbered citations, next to the full text of § 45 of the Labour Code and a link to Slov-Lex](docs/screenshots/answer.webp)

A question outside the covered laws gets a clear "not covered" instead of a guess:

![A question about child allowance, which is outside the covered laws: Paragraf says the laws it knows do not answer it](docs/screenshots/refusal.webp)

Answers are not legal advice. Every citation links to the official text on [Slov-Lex](https://www.slov-lex.sk).

## What it covers

Six laws, each pinned to one version in [corpus.toml](backend/corpus.toml): the Civil Code, the Labour Code, the Trade Licensing Act, the Consumer Protection Act, the Copyright Act and the Income Tax Act. Only the ingest step and the eval questions know about law, so the same pipeline can serve another set of documents.

## How it works

```text
ingest (once per corpus change)
  Slov-Lex HTML -> one chunk per § -> bge-m3 embedding (local, CPU) -> PostgreSQL + pgvector

question
  -> LLM rewrites it into legal terms
  -> embed both -> vector search, results interleaved -> top 20 numbered as sources
  -> LLM writes a structured answer: supported?, text with [n] markers, source numbers
  -> code drops numbers that were not in the prompt; nothing left means "not found"
  -> answer + links to the cited §
```

- **Citations are checked in code.** The model cites sources by their number in the prompt, never by a § it remembers. A number that was not in the prompt is dropped, and an answer with no valid citation becomes "not found" ([0005](docs/decisions/0005-citations-by-source-number.md)).
- **Embeddings run locally,** the LLM does not. bge-m3 handles Slovak and English in one vector space and runs as int8 ONNX on the CPU ([0003](docs/decisions/0003-local-bge-m3-no-local-llm.md)). Answers, rewriting and reranking use free-tier Gemini through Pydantic AI, so any provider can be swapped in with one setting ([0004](docs/decisions/0004-free-tier-llms-through-pydantic-ai.md)).
- **The answer language is decided in code.** A small detector tells English from Slovak, and the prompt names the language ([0011](docs/decisions/0011-answer-language-named-in-the-prompt.md)).
- **Failures degrade, they do not invent.** A busy model is retried; reranking falls back to a second model, then to plain vector order; answering never falls back to a model that has not passed the refusal checks ([0012](docs/decisions/0012-fallback-model-for-reranking-only.md)).

| Part | Choice |
| --- | --- |
| Backend | Python 3.14, uv, ruff, pytest |
| Frontend | SvelteKit 3 with TypeScript, prerendered by the static adapter; pnpm, ESLint, Prettier, Vitest |
| Storage and search | PostgreSQL 18 with pgvector, Postgres full-text search for the keyword side |
| Embeddings | `BAAI/bge-m3`, int8 ONNX through fastembed |
| LLM | Gemini 3.5 Flash-Lite (free tier) through Pydantic AI, structured output |
| Interfaces | CLI, FastAPI, the web page, MCP tools (FastMCP) |
| Observability | OpenTelemetry traces with token counts, to Langfuse or any OTLP backend |
| Delivery | Docker image built and scanned (Trivy) in GitHub Actions and published to GHCR |

## Evaluation

[backend/evals/questions.jsonl](backend/evals/questions.jsonl) holds 98 hand-written questions, half in Slovak and half in English. 14 have no answer in the corpus and test that Paragraf declines. The first 57 paraphrase the text of their provision; the rest are harder on purpose: everyday wording ("my boss wants me to work on Christmas Day"), answers spread over two §, questions about laws that are not in the corpus, and § asked for by number.

Each run writes a dated report to [backend/evals/results/](backend/evals/results/). Model responses are cached and committed, so a rerun reproduces the numbers without spending quota.

Finding the right provision, on the answerable questions:

| Strategy | Right § first | In the top 5 | On everyday wording, first |
| --- | --- | --- | --- |
| Vector search (82 questions) | 0.66 | 0.88 | 0.20 |
| Vector top 20, reranked by the LLM | 0.89 | 0.93 | 0.69 |
| **The question also rewritten into legal terms, then reranked** | **0.95** | **1.00** | **0.92** |

Hybrid search (vector and keyword results fused) was measured on the first 57 questions and ranked worse than vector search alone (right § first 0.57 against 0.74).

Reranking helps people who read the search results. Answers are as good without it, because the answering model reads all 20 provisions itself, so they skip that call ([0015](docs/decisions/0015-answer-from-the-top-20-without-reranking.md)):

| Metric | Result |
| --- | --- |
| Refusal accuracy (answers what it can, declines what it cannot) | 0.98 |
| Citation precision / recall | 0.84 / 0.96 |
| Answer in the language of the question | 0.98 |
| Every claim backed by the cited provisions, by an LLM judge | 0.91 |

A question costs two model calls, about 15,000 input tokens and 3 seconds at the median, nearly all of it for the answer.

The full tables, by language and question kind, are in [docs/features/evaluation.md](docs/features/evaluation.md).

## What did not work

Kept because they shaped the design as much as what did work:

- **Hybrid search made ranking worse.** Keyword search matches nothing on English questions and little on inflected Slovak. BM25, prefix stemming and weighted fusion did not fix it ([0007](docs/decisions/0007-hybrid-search-off-by-default.md)).
- **A local cross-encoder was too slow.** `bge-reranker-v2-m3` ranked well but took 145 to 200 seconds per question on the CPU. One extra LLM call takes 2 to 5 seconds ([0009](docs/decisions/0009-llm-reranker-by-default.md)).
- **"Answer in the language of the question" was ignored.** After pages of Slovak sources, the model answered 91 % of English questions in Slovak. Repeating the rule and letting the model name the language first both failed; naming the language from code fixed it ([0011](docs/decisions/0011-answer-language-named-in-the-prompt.md)).
- **The fallback model invented answers.** It ranked as well as the default, but answered all four questions about laws outside the corpus, so it backs up rewriting and reranking only ([0012](docs/decisions/0012-fallback-model-for-reranking-only.md)).
- **More candidates did not fix everyday wording.** "I lent a friend money five years ago" never reaches limitation periods (premlčanie): the right § is not even in the vector top 50. Rewriting the question into legal terms did, but only mixed with the question's own results; the rewrite alone lost questions that were already worded like the law ([0014](docs/decisions/0014-rewrite-the-question-before-searching.md)).

## Using it

The repository has two parts: [backend/](backend/), the Python package with the API, and [frontend/](frontend/), the web page. Set up the database and ingest the laws first (see [Development](#development)). Commands that call the LLM need a `GOOGLE_API_KEY` in `backend/.env` (see [backend/.env.example](backend/.env.example)). From `backend/`:

```bash
uv run --env-file .env paragraf ask "Koľko dní dovolenky mi patrí?"
```

```bash
uv run --env-file .env uvicorn paragraf.api:app
```

The second command serves the web page at `/` (once built, see [Development](#development)), the HTTP API (`/ask`, `/search`, OpenAPI docs at `/docs`) and the MCP tools at `/mcp/`. To give an agent such as Claude the MCP tools over stdio:

```bash
claude mcp add paragraf -- uv run --directory /path/to/paragraf/backend paragraf mcp
```

## Development

Requires [uv](https://docs.astral.sh/uv/), Docker, and Node 24 with pnpm for the web page.

```bash
git clone https://github.com/AkosKappel/Paragraf.git && cd Paragraf/backend
uv sync
docker compose up -d
uv run paragraf ingest
uv run pytest
uv run ruff check && uv run ruff format --check
```

`docker compose up -d` starts PostgreSQL 18 with pgvector on `localhost:5438`. `paragraf ingest` downloads the laws and embeds them on the CPU, which takes about 90 minutes the first time; later runs embed only what changed. `uv run paragraf eval --label <name> [--answers]` runs the question set.

The web page is a SvelteKit app, prerendered to static files that the API serves. From `frontend/`:

```bash
pnpm install
pnpm dev      # http://localhost:5173, passes API calls to uvicorn on port 8000
pnpm build    # writes the site into backend/src/paragraf/web for the API to serve
pnpm lint && pnpm check && pnpm test
```

The [Dockerfile](Dockerfile) at the root builds both into one image.

The project's context lives in [docs/](docs/): the [spec](docs/spec.md), the [backlog](docs/backlog.md), one file per [feature](docs/features/) and one record per [design decision](docs/decisions/).

## License

[MIT](LICENSE). The law texts come from Slov-Lex and are not protected by copyright (Act 185/2015, § 5 b).
