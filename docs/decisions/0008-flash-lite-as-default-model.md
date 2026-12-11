# 0008: Gemini 3.5 Flash-Lite as the default model

*Status: Accepted · Date: 2026-12-11*

## Context

[0004](0004-free-tier-llms-through-pydantic-ai.md) chose free-tier models through Pydantic AI, and the first default was `google:gemini-3.8-flash`. On 2026-12-11 its free tier stopped the answer baseline after a few questions: it allows 20 requests a day per project. The eval set needs 57 requests per run, and a public demo needs many more.

## Options

- **Keep Gemini 3.8 Flash:** the stronger model, but one eval run would take three days and the demo would stop after 20 questions a day.
- **Gemini 3.5 Flash-Lite:** a smaller model with a much larger free quota. portfolio-assistant already runs on it. It completed the 57-question baseline in one run.
- **Another provider (Groq, OpenRouter):** possible through `PARAGRAF_MODEL`, but needs a second key and its own baseline.

## Decision

`google:gemini-3.5-flash-lite` is the default. The first answer baseline (refusal accuracy 0.95, citation precision 0.84, citation recall 0.93) is with this model.

## Consequences

- Eval runs and the demo fit the free tier.
- Gemini 3.8 Flash stays available through `PARAGRAF_MODEL` for a comparison run spread over several days, cached as usual.
- A fallback provider for 503 spells (both Gemini models were briefly unavailable on 2026-12-11) is still open, for M4.
