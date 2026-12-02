# 0004: Free-tier LLMs through Pydantic AI

*Status: Accepted · Date: 2026-12-02*

## Context

The answer step needs an LLM that writes good Slovak and returns validated structured output. The project should cost nothing to run, and the evaluation should be able to compare models.

## Options

- **Call one provider's SDK directly:** the least code, but each new provider means new code, and structured output differs per SDK.
- **Pydantic AI:** one interface for many providers, output validated against a Pydantic model, tools for the agent milestone, and OpenTelemetry built in.
- **LangChain or LlamaIndex:** larger frameworks whose abstractions would hide the retrieval this project wants to show and measure.

## Decision

Pydantic AI with free tiers and no payment method on any account, as in portfolio-assistant. Gemini through Google AI Studio first; the model is set by `PARAGRAF_MODEL`.

## Consequences

- Swapping or comparing models is a setting, not a code change.
- Free tiers have daily limits. Eval runs cache responses and the question set stays small.
- Google may use free-tier prompts to improve its models. The prompts hold public law text and the visitor's question, which the demo page has to say.
