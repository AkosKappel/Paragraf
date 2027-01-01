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

Two projects: `backend/` (Python, uv only, `uv.lock`) and `frontend/` (SvelteKit, pnpm). Run each command in its folder. Backend commands that call an LLM need `--env-file .env` (copy `backend/.env.example` to `backend/.env`).

| Command | What it does |
| --- | --- |
| `docker compose up -d` (in `backend/`) | PostgreSQL 18 with pgvector on `127.0.0.1:5438` |
| `uv run paragraf ingest [108/2024 ...]` | Downloads the laws in `corpus.toml` (cached in `data/`), embeds the provisions whose text changed and replaces the rows. An empty database takes about 90 minutes. `--fresh` embeds everything again, needed after changing the embedding model or its settings |
| `uv run paragraf outdated` | Lists laws with a newer version in force than the pinned one; exits 1 if there are any. Runs weekly in `.github/workflows/laws.yml` |
| `uv run --env-file .env paragraf search "..." [--retrieval vector\|rewrite\|hybrid]` | Prints the top provisions. The default `rerank` calls the LLM; `--retrieval vector` needs no key |
| `uv run --env-file .env paragraf ask "..."` | Answer with citations |
| `uv run paragraf eval --label <name> [--answers [--judge]] [--cache DIR]` | Runs `evals/questions.jsonl`, writes `evals/results/<date>-<name>.md` with tokens and seconds per LLM call. `--answers` calls the LLM (needs `--env-file .env`); an empty `--cache` folder measures with fresh calls |
| `uv run --env-file .env uvicorn paragraf.api:app` | Web page at `/`, HTTP API on port 8000, OpenAPI docs at `/docs` |
| `uv run paragraf mcp` | MCP tools over stdio (the API also serves them at `/mcp/`) |
| `uv run pytest` | Unit tests (no database, network or model needed) |
| `uv run ruff check && uv run ruff format --check` | Lint and format check; CI runs the same plus the tests |
| `pnpm dev` | Web page on port 5173, passing API paths to uvicorn on port 8000 |
| `pnpm build` | Prerenders the web page into `backend/src/paragraf/web/` (ignored), which the API serves |
| `pnpm lint && pnpm check && pnpm test` | Prettier and ESLint, svelte-check, Vitest; CI runs them and the build |

## Layout

| Path | Contents |
| --- | --- |
| `backend/src/paragraf/slovlex.py` | Slov-Lex specific: URLs and HTML parsing into provisions |
| `backend/src/paragraf/embed.py` | bge-m3 embeddings (int8 ONNX through fastembed) |
| `backend/src/paragraf/db.py` | Storing chunks, vector and keyword search |
| `backend/src/paragraf/retrieval.py` | Retrieval strategies (vector, hybrid with RRF, rewrite, rerank) |
| `backend/src/paragraf/rewrite.py` | LLM rewrite of the question into legal Slovak, searched alongside it |
| `backend/src/paragraf/rerank.py` | LLM reranking of the 20 candidates |
| `backend/src/paragraf/llm.py` | The one place that calls the hosted LLM |
| `backend/src/paragraf/ingest.py` | Corpus download, parse, embed, store |
| `backend/src/paragraf/language.py` | English or Slovak, for the answer prompt and the eval |
| `backend/src/paragraf/answer.py` | The LLM call with structured output and citation checks |
| `backend/src/paragraf/judge.py` | LLM judge for the eval: claims the cited provisions do not back |
| `backend/src/paragraf/evaluate.py` | Eval runner, metrics and report |
| `backend/src/paragraf/pipeline.py` | The query path shared by the CLI and the API, with its trace spans |
| `backend/src/paragraf/tracing.py` | OpenTelemetry setup (Langfuse or any OTLP backend), off unless configured |
| `backend/src/paragraf/api.py` | FastAPI app: API, web page, MCP at `/mcp/` |
| `backend/src/paragraf/guard.py` | Rate limit and Turnstile for the endpoints that call the LLM |
| `backend/src/paragraf/web/` | The built web page (ignored); `pnpm build` writes it, the API serves it |
| `backend/src/paragraf/mcp_server.py` | MCP tools (FastMCP) |
| `backend/src/paragraf/cli.py` | `paragraf` command |
| `backend/tests/` | Python unit tests |
| `backend/evals/` | Questions, dated reports in `results/`, cached model responses in `cache/` |
| `backend/corpus.toml` | Laws and their pinned version dates |
| `backend/db/schema.sql` | Idempotent schema: applied when the dev database is first created; re-apply after a change with `docker compose exec -T db psql -U paragraf < db/schema.sql` (in `backend/`) |
| `backend/compose.yaml` | The dev database; named `paragraf` so its volume keeps its name |
| `frontend/` | The web page: SvelteKit 3, prerendered by the static adapter (see `docs/features/web.md`) |
| `deploy/` | Production Compose files, nginx config and first setup; the live copies are in `~/deploy/paragraf` |
| `Dockerfile` | One image: a Node stage builds the page, then the API with the page inside; CI publishes it to GHCR from `main` |

## Rules

- **Evaluation decides.** A retrieval or prompt change is kept only when the eval numbers support it. Record each run's numbers, including the ones that went down.
- **Citations are checked in code.** The model cites sources by their number in the prompt. Numbers that were not in the prompt are dropped. No citation left means "not found", never an uncited answer.
- **Domain boundary.** Only `slovlex.py`, `corpus.toml`, the eval questions and the web page's text know about law. Keep everything else generic.
- **Pinned corpus.** Version dates in `corpus.toml` change only on purpose, together with a fresh eval run. A law's versions and their effective dates are listed at `https://static.slov-lex.sk/static/SK/ZZ/<year>/<number>/`.
- **Machine load.** Ingesting embeds the whole corpus on the CPU. Check `free -m` first, run it on its own, never in CI. The embedder uses 4 threads.
- **Secrets.** API keys live in `backend/.env` (ignored). `backend/.env.example` lists the names only.
