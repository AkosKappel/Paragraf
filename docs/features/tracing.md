# Tracing

Every `ask`, `search` and API request can send an OpenTelemetry trace: a span per step, and a span per LLM call with the model, the token counts and (in Langfuse) the cost.

```text
ask                                  question, answered, cited §
├── retrieve                         strategy, k, retrieved §
│   ├── embed
│   ├── rewrite                      the rewritten query
│   │   └── invoke_agent Query       input and output tokens
│   │       └── chat gemini-3.5-flash-lite
│   └── rerank                       only with the rerank strategy
└── answer
    └── invoke_agent ModelAnswer     input and output tokens
        └── chat gemini-3.5-flash-lite
```

## Turning it on

Tracing is off unless one of these is set in `.env` (see `backend/.env.example`):

- `LANGFUSE_PUBLIC_KEY` and `LANGFUSE_SECRET_KEY` from a Langfuse project. Langfuse Cloud's free tier is enough; `LANGFUSE_BASE_URL` picks the region (EU by default).
- `OTEL_EXPORTER_OTLP_ENDPOINT`, plus `OTEL_EXPORTER_OTLP_HEADERS` if the backend needs them, for any other OTLP/HTTP backend (Jaeger, Grafana Tempo, Honeycomb).

## How it works

- `tracing.setup()` runs at the start of the CLI and the API. It installs a batching OTLP/HTTP exporter and calls Pydantic AI's `Agent.instrument_all()`, which adds the LLM spans with the standard `gen_ai.*` attributes. The last spans are flushed when the process exits.
- `pipeline.py` adds the Paragraf spans with `paragraf.*` attributes. Each agent is named after its output type, so the LLM spans read `Ranking` and `ModelAnswer`.
- Langfuse takes OTLP directly, so there is no Langfuse SDK: the same code works with any backend. The `x-langfuse-ingestion-version: 4` header makes traces appear at once instead of minutes later.

Checked on 2026-12-15 against a local OTLP receiver. On one Slovak question in a fresh CLI process: embedding 5.3 s (loading the model), rerank 4.0 s (1.4 s of it the model call, 7,931 input tokens), answer 11.2 s (2,469 input and 294 output tokens), 20.7 s in all. The API loads the model at startup, so its requests skip the first 5 s.

## Limits

- Traces include the question, the prompts and the answers. Questions to a public demo would be stored in the tracing backend: the demo page must say so, or `InstrumentationSettings(include_content=False)` keeps them out.
- The MCP tools add no Paragraf spans of their own.
- No metrics or logs over OpenTelemetry, only traces. The eval reports tokens and seconds per call ([evaluation](evaluation.md#cost-per-question-2026-12-16)).
- Not yet sent to Langfuse itself: that needs the owner's keys.
