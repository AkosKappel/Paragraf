# Paragraf

Answers questions about Slovak law with citations to the exact provision, and says so when the sources do not cover a question. The workspace rules in `~/projects/AGENTS.md` apply; this file adds what is specific to Paragraf.

## Project context

All context lives in `docs/` and is committed, so every session starts from the same state:

| File | Contents |
| --- | --- |
| [docs/spec.md](docs/spec.md) | Goals, design, evaluation plan, milestones |
| [docs/backlog.md](docs/backlog.md) | Progress and open work, with a dated snapshot at the top |
| [docs/features/](docs/features/) | One file per feature: what it does, how it works, its limits |
| [docs/decisions/](docs/decisions/) | One record per design decision: context, options, decision, consequences |

Keep them current in the same commit as the change: a new or changed feature updates its feature file, a design choice gets a decision record, finished or new work updates the backlog.

## Commands

uv only (`uv.lock`). Commands that call an LLM need `--env-file .env` (copy `.env.example`).

| Command | What it does |
| --- | --- |
| `docker compose up -d` | PostgreSQL 18 with pgvector on `127.0.0.1:5438` |
| `uv run paragraf ingest [108/2024 ...]` | Downloads the laws in `corpus.toml` (cached in `data/`), embeds them and replaces their rows. All laws take about 90 minutes; name only the ones that changed |
| `uv run --env-file .env paragraf search "..." [--retrieval vector\|hybrid]` | Prints the top provisions. The default `rerank` calls the LLM; `--retrieval vector` needs no key |
| `uv run --env-file .env paragraf ask "..."` | Answer with citations |
| `uv run paragraf eval --label <name> [--answers] [--cache DIR]` | Runs `evals/questions.jsonl`, writes `evals/results/<date>-<name>.md` with tokens and seconds per LLM call. `--answers` calls the LLM (needs `--env-file .env`); an empty `--cache` folder measures with fresh calls |
| `uv run --env-file .env uvicorn paragraf.api:app` | Web page at `/`, HTTP API on port 8000, OpenAPI docs at `/docs` |
| `uv run paragraf mcp` | MCP tools over stdio (the API also serves them at `/mcp/`) |
| `uv run pytest` | Unit tests (no database, network or model needed) |
| `uv run ruff check && uv run ruff format --check` | Lint and format check; CI runs the same plus the tests |
| `pnpm dev` (in `frontend/`) | Web page on port 5173, passing API paths to uvicorn on port 8000 |
| `pnpm build` (in `frontend/`) | Prerenders the web page into `src/paragraf/web/` (ignored), which the API serves |
| `pnpm lint && pnpm check && pnpm test` (in `frontend/`) | Prettier and ESLint, svelte-check, Vitest; CI runs them and the build |

## Layout

| Path | Contents |
| --- | --- |
| `src/paragraf/slovlex.py` | Slov-Lex specific: URLs and HTML parsing into provisions |
| `src/paragraf/embed.py` | bge-m3 embeddings (int8 ONNX through fastembed) |
| `src/paragraf/db.py` | Storing chunks, vector and keyword search |
| `src/paragraf/retrieval.py` | Retrieval strategies (vector, hybrid with RRF, rerank) |
| `src/paragraf/rerank.py` | LLM reranking of the vector top 20 |
| `src/paragraf/llm.py` | The one place that calls the hosted LLM |
| `src/paragraf/ingest.py` | Corpus download, parse, embed, store |
| `src/paragraf/language.py` | English or Slovak, for the answer prompt and the eval |
| `src/paragraf/answer.py` | The LLM call with structured output and citation checks |
| `src/paragraf/evaluate.py` | Eval runner, metrics and report |
| `src/paragraf/pipeline.py` | The query path shared by the CLI and the API, with its trace spans |
| `src/paragraf/tracing.py` | OpenTelemetry setup (Langfuse or any OTLP backend), off unless configured |
| `src/paragraf/api.py` | FastAPI app: API, web page, MCP at `/mcp/` |
| `src/paragraf/guard.py` | Rate limit and Turnstile for the endpoints that call the LLM |
| `frontend/` | The web page: SvelteKit 3, prerendered by the static adapter, pnpm |
| `src/paragraf/web/` | The built web page (ignored); `pnpm build` writes it, the API serves it |
| `src/paragraf/mcp_server.py` | MCP tools (FastMCP) |
| `src/paragraf/cli.py` | `paragraf` command |
| `evals/` | Questions, dated reports in `results/`, cached model responses in `cache/` |
| `corpus.toml` | Laws and their pinned version dates |
| `Dockerfile` | API image; CI publishes it to GHCR from `main` |
| `db/schema.sql` | Idempotent schema: applied when the dev database is first created; re-apply after a change with `docker compose exec -T db psql -U paragraf < db/schema.sql` |

## Rules

- **Evaluation decides.** A retrieval or prompt change is kept only when the eval numbers support it. Record each run's numbers, including the ones that went down.
- **Citations are checked in code.** The model cites sources by their number in the prompt. Numbers that were not in the prompt are dropped. No citation left means "not found", never an uncited answer.
- **Domain boundary.** Only `slovlex.py`, `corpus.toml` and the eval questions know about law. Keep everything else generic.
- **Pinned corpus.** Version dates in `corpus.toml` change only on purpose, together with a fresh eval run. A law's versions and their effective dates are listed at `https://static.slov-lex.sk/static/SK/ZZ/<year>/<number>/`.
- **Machine load.** Ingesting embeds the whole corpus on the CPU. Check `free -m` first, run it on its own, never in CI. The embedder uses 4 threads.
- **Secrets.** API keys live in `.env` (ignored). `.env.example` lists the names only.
