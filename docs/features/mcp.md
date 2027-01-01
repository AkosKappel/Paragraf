# MCP tools

Paragraf serves its corpus as [Model Context Protocol](https://modelcontextprotocol.io) tools, so an agent such as Claude can search Slovak law and read provisions itself.

| Tool | Returns |
| --- | --- |
| `list_laws` | The laws in the corpus: number, name, pinned version and link |
| `search_law(query, k=8)` | The `k` provisions (1 to 20) closest in meaning to the query. Text over 1,500 characters is cut, with `truncated: true` |
| `get_provision(law, section)` | The full text of one §. `section` takes `52`, `52a` or `§ 52`; both are at most 20 characters |

Every provision carries the law, its name, the § label, the heading and a link to the official text. A wrong § or law comes back as a tool error that says what to use instead. Internal errors, such as a database that is down, come back without details; the app log has them.

## Connecting

Over stdio, from a checkout with the database running:

```bash
claude mcp add paragraf -- uv run --directory /path/to/paragraf/backend paragraf mcp
```

Over HTTP, the API serves the same tools at `/mcp/` (streamable HTTP, stateless).

## How it works

- `mcp_server.py` defines the tools with FastMCP; `paragraf mcp` runs them over stdio, and `api.py` mounts them into the FastAPI app.
- `search_law` is vector search without the LLM reranker. The calling agent is itself a language model and judges relevance, so the tools need no API key and use no quota, and a search takes about half a second once the model is loaded.
- Search results give a preview of long §, because a dozen full provisions can run to tens of thousands of characters; the agent reads the ones it needs with `get_provision`.

## Limits

- Vector order only: on the eval set the right § is first 66 % of the time and in the top 5 88 % (rerank: 94 % and 97 %). An agent should search with `k` of 8 or more.
- No `follow_reference` tool, which the spec planned: references to other laws are footnotes the parser drops, and a reference inside the same law is a `get_provision` call.
- No authentication on `/mcp/`: the tools make no LLM calls, so they spend no quota. Each search embeds the query on the CPU, so queries are at most 1,000 characters, and the deploy's nginx allows 30 requests a minute per address (an IPv6 /64 counts as one; burst 20) and its Compose file caps the app at 4 CPUs.
