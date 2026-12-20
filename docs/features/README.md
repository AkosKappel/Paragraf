# Features

One file per feature: what it does, how it works, and its known limits. Update the file in the same commit as the change.

| Feature | Command | Since |
| --- | --- | --- |
| [Corpus ingestion](ingest.md) | `paragraf ingest` | M1 |
| [Search](search.md) (vector, hybrid) | `paragraf search` | M1, hybrid M3 |
| [Answers with citations](answers.md) | `paragraf ask` | M1 |
| [Evaluation](evaluation.md) | `paragraf eval` | M2 |
| [HTTP API](api.md) | `uvicorn paragraf.api:app` | M4 |
| [MCP tools](mcp.md) | `paragraf mcp`, `/mcp/` | M4 |
| [Web page](web.md) | `/` and `/sk/` on the API; `pnpm dev` in `frontend/` | M5 |
| [Tracing](tracing.md) | Langfuse or any OTLP backend, set in `.env` | M4 |
