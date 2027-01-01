# Answers with citations

`uv run --env-file .env paragraf ask "question" [-k 20]` answers from the retrieved provisions and lists each cited provision with a link to its official text.

## How it works

1. Retrieve the top 20 provisions: the results of the question and of its rewrite into legal terms, interleaved but not reranked ([search](search.md), [0015](../decisions/0015-answer-from-the-top-20-without-reranking.md)). A question costs two LLM calls.
2. Number them `[1]` to `[k]` in the prompt, each with the law's name and number, the § label, its heading and its text.
3. A Pydantic AI agent returns a validated `ModelAnswer`: `supported`, `answer` with inline `[n]` markers, and `sources` as numbers ([0005](../decisions/0005-citations-by-source-number.md)).
4. `resolve` drops source numbers that were not in the prompt. If `supported` is false, the answer is empty, or no valid source is left, the reply is "not found". An answer that names its sources but has no valid `[n]` marker in the text (24 of 500 cached evaluation answers, 20 of them with a single source) gets one marker for all of them at its end, so it always links to a §.
5. Each citation links to `https://static.slov-lex.sk/static/SK/ZZ/<year>/<number>/<version>.html#<element id>`.

The model is `google:gemini-3.5-flash-lite` by default ([0008](../decisions/0008-flash-lite-as-default-model.md)). `PARAGRAF_MODEL` takes any Pydantic AI model string ([0004](../decisions/0004-free-tier-llms-through-pydantic-ai.md)).

## Answer language

The answer comes in the language of the question. `language.detect` tells English from Slovak by counting short function words (`the`, `is`, `how` against `je`, `sa`, `koľko`), with Slovak letters deciding a tie. Common Slovak words also count without their accents. The prompt then ends with `Write the answer in English.` or `... in Slovak.` ([0011](../decisions/0011-answer-language-named-in-the-prompt.md)). It detects all 82 eval questions correctly. Any other language is treated as one of the two.

## Limits

- One question at a time, no follow-up questions.
- A marker added at the end covers the whole answer: with several sources it does not say which claim rests on which.
- Citations point to the whole §, not the odsek or písmeno.
- Whether `supported: false` comes back when it should is measured by refusal accuracy in the [evaluation](evaluation.md).
- No fallback model for answers: the one tried answered questions the corpus does not cover ([0012](../decisions/0012-fallback-model-for-reranking-only.md)). A busy model is retried after 2 and 5 seconds; after that, or when the quota is exhausted, the command ends, or the API returns 503.
- Only English and Slovak questions; the detector's word lists were checked against the eval questions, so unusual phrasings may still pick the wrong one.
