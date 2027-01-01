# HTTP API

`uvicorn paragraf.api:app` serves the same query path as the CLI ([search](search.md), [answers](answers.md)). OpenAPI docs are at `/docs`.

| Endpoint | Does |
| --- | --- |
| `GET /`, `GET /sk/` | The [web page](web.md) in English and Slovak, prerendered static files from `backend/src/paragraf/web/` (a 404 until `pnpm build` has run) |
| `GET /config`, `GET /laws` | What the page needs: the Turnstile site key, the laws and their versions |
| `GET /health` | `{"status": "ok"}`, for the container health check |
| `GET /search?q=...&k=8&strategy=rerank` | The top `k` provisions (1 to 20), each with its number `n`, law, label, heading, link and text |
| `/mcp/` | The [MCP tools](mcp.md) over streamable HTTP |
| `POST /ask` `{"question": "...", "k": 8}` | `{"answer": "... [2]", "citations": [...], "language": "sk"}`. `answer` is `null` when the sources do not cover the question; `language` (`en` or `sk`) is the question's, which the answer follows. Each citation's `n` is the `[n]` in the answer |

## How it works

- `pipeline.py` holds the query path shared by the CLI and the API: embed, retrieve, link to Slov-Lex.
- Endpoints are sync functions, so FastAPI runs each in a worker thread while the embedding, the database and the LLM block.
- The embedding model loads at startup. The first start of a container downloads it into `PARAGRAF_MODEL_DIR` ([0010](../decisions/0010-model-downloaded-into-a-volume.md)).
- If the rewrite or the reranker's LLM call fails or is blocked, the request goes on without it: the reranker keeps the vector order instead of failing ([search](search.md#rerank-default)).
- If the answer's LLM call fails, or the database is down, the API returns 503 with a short message. A question the model's safety filter blocks is a 400 that suggests other words.
- Questions must be 3 to 1,000 characters; anything else is a 422, and so is text the database refuses (a NUL character in a hybrid search).
- `/ask` and `/search` call the LLM, so they are rate-limited and can require Turnstile ([web page](web.md#protecting-the-free-quota)).
- The access log leaves out the query string, so questions to `/search` are not logged.
- A model that answers 503 "high demand" is retried after 2 and 5 seconds before the request fails. A call without an answer ends after 30 seconds and goes to the fallback model, if there is one.

## Docker

The `Dockerfile` at the repository root builds the image in three stages: Node and pnpm prerender the web page, uv installs the locked dependencies and the package with the page inside, and the final `python:3.14-slim` image runs uvicorn on port 8000 as a non-root user. CI builds it on every push and publishes `ghcr.io/<owner>/paragraf` (`latest` and the commit SHA) from `main`.

```bash
docker run -p 127.0.0.1:8000:8000 -v paragraf-models:/models --env-file backend/.env \
  -e DATABASE_URL=postgresql://... ghcr.io/<owner>/paragraf
```

The image is 660 MB; the running container uses about 1 GB of RAM, mostly the embedding model.

## Limits

- One database connection per request, no pool. Enough for a rate-limited demo.
- The answer comes back in one piece, not streamed.
