# Answers with citations

`uv run --env-file .env paragraf ask "question" [-k 8]` answers from the retrieved provisions and lists each cited provision with a link to its official text.

## How it works

1. Retrieve the top `k` provisions ([search](search.md)); by default the LLM reranks the vector top 20 first, so a question costs two LLM calls.
2. Number them `[1]` to `[k]` in the prompt, each with the law's name and number, the § label, its heading and its text.
3. A Pydantic AI agent returns a validated `ModelAnswer`: `supported`, `answer` with inline `[n]` markers, and `sources` as numbers ([0005](../decisions/0005-citations-by-source-number.md)).
4. `resolve` drops source numbers that were not in the prompt. If `supported` is false, the answer is empty, or no valid source is left, the reply is "not found".
5. Each citation links to `https://static.slov-lex.sk/static/SK/ZZ/<year>/<number>/<version>.html#<element id>`.

The model is `google:gemini-3.5-flash-lite` by default ([0008](../decisions/0008-flash-lite-as-default-model.md)). `PARAGRAF_MODEL` takes any Pydantic AI model string ([0004](../decisions/0004-free-tier-llms-through-pydantic-ai.md)).

## Limits

- One question at a time, no follow-up questions.
- Citations point to the whole §, not the odsek or písmeno.
- Whether `supported: false` comes back when it should is measured by refusal accuracy in the [evaluation](evaluation.md).
- No retries or fallback model yet: a free-tier quota error ends the command with that error.
