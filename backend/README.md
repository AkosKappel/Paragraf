# Paragraf backend

The Python package `paragraf`: ingest, retrieval, answers with checked citations, evaluation, the HTTP API (which also serves the built web page from `src/paragraf/web/`) and the MCP tools. Run the commands below from this folder.

```bash
uv sync
docker compose up -d                              # PostgreSQL 18 with pgvector on localhost:5438
uv run paragraf ingest                            # about 90 minutes for all six laws
uv run --env-file .env uvicorn paragraf.api:app   # API on port 8000
uv run pytest
uv run ruff check && uv run ruff format --check
```

The project overview, architecture and evaluation results are in the [main README](../README.md).
