# Paragraf: specification

Paragraf answers questions about Slovak law in Slovak or English. Every claim it makes cites the exact provision (`§ 52 ods. 2 Zákonníka práce`), and it says it does not know when the cited text does not support an answer. Its main deliverable is the evaluation: how well retrieval and answers work, how each change moved the numbers, and where the system still fails.

## Goals

1. Grounded answers with citations that resolve to the real provision on Slov-Lex.
2. A reproducible evaluation that measures retrieval and answer quality separately and drives every design decision.
3. Production basics: an API, tracing with token and cost tracking, Docker, CI and a public demo.

Not in scope: legal advice, case law, laws outside the pinned corpus, user accounts, chat history across sessions, fine-tuning an LLM.

## Corpus

Source: the consolidated texts on [Slov-Lex](https://www.slov-lex.sk), served as static HTML at `https://static.slov-lex.sk/static/SK/ZZ/<year>/<number>/<YYYYMMDD>.html`, one file per version. The text of a legal regulation is not protected by copyright (Act 185/2015, § 5 b), and `www.slov-lex.sk/robots.txt` allows crawling. Downloads are cached on disk and fetched once.

Initial corpus, each pinned to one version date in `corpus.toml` so evaluation runs are reproducible:

| Law | Number |
| --- | --- |
| Občiansky zákonník (Civil Code) | 40/1964 |
| Zákonník práce (Labour Code) | 311/2001 |
| Živnostenský zákon (Trade Licensing Act) | 455/1991 |
| Zákon o ochrane spotrebiteľa (Consumer Protection Act) | 108/2024 |
| Autorský zákon (Copyright Act) | 185/2015 |
| Zákon o dani z príjmov (Income Tax Act) | 595/2003 |

The sitemaps list laws but not version dates, so the version dates are chosen by hand from the portal.

The HTML has stable anchors for every unit: `paragraf-5`, `paragraf-5.odsek-1`, `paragraf-5.odsek-1.pismeno-b`. Headings are in `paragrafNadpis`, and cross-references are links (`citacnyOdkazJednoduchy`) to other anchors. A citation is the pair `(law, anchor)`, so it can be checked by exact match and linked to the source.

Only the ingest step and the eval set are specific to law. Moving to another domain means replacing those two parts.

## Architecture

```text
ingest (offline, once per corpus change)
  Slov-Lex HTML -> parse into provisions -> chunk -> embed (bge-m3) -> Postgres

query
  question -> retrieve (vector | keyword | hybrid) -> rerank (optional)
           -> LLM with structured output -> answer + citations | "not found"
           -> validate citations against the retrieved chunks
```

| Layer | Choice |
| --- | --- |
| Language and tooling | Python 3.14, uv, ruff, pytest |
| Parsing | BeautifulSoup |
| Storage and search | PostgreSQL 18 with pgvector, plus Postgres full-text search for the keyword side |
| Embeddings | `BAAI/bge-m3` (1024 dimensions), run locally on CPU with ONNX int8 |
| Reranker | Chosen by evaluation: local `bge-reranker-v2-m3` against a hosted reranker |
| LLM layer | Pydantic AI: structured output, tools, any provider, OpenTelemetry built in |
| LLM provider | Free tiers with fallback (Gemini via Google AI Studio first, then Groq and OpenRouter). No payment method on any account |
| API | FastAPI |
| Observability | OpenTelemetry traces to Langfuse Cloud (free tier): spans per step, tokens and cost per request |
| Agent tools (M4) | FastMCP server with `list_laws`, `search_law` and `get_provision` ([mcp](features/mcp.md)) |
| UI (M5) | A web page in English and Slovak with the answer and its citations next to the cited text: SvelteKit, prerendered to static files the API serves ([web](features/web.md)) |

No LLM runs locally. The embedding model must run wherever queries are embedded, because queries and documents have to use the same model.

### Data model

One table, `chunks`: law, version date, anchor, label (`§ 5 ods. 1`), heading, text and the embedding. The keyword index and other columns are added by the milestone that needs them.

### Answer contract

The LLM returns a validated object, never free text:

```python
class Answer(BaseModel):
    supported: bool  # false -> the app replies that the sources do not cover it
    answer: str  # in the language of the question
    citations: list[Citation]  # (law, anchor) pairs, each from the retrieved chunks
```

Citations not found among the retrieved chunks are removed. If no citation is left, the reply becomes "not found".

## Evaluation

`backend/evals/questions.jsonl` has about 50 hand-written questions, about half in Slovak and half in English:

```json
{"id": "lc-012", "lang": "sk", "question": "...", "expected": [{"law": "311/2001", "anchor": "paragraf-52"}], "answerable": true}
```

About 10 questions have no answer in the corpus (`answerable: false`) and test that the system declines.

| Metric | Measures |
| --- | --- |
| Hit rate @5, MRR | Whether retrieval finds an expected provision, and how high it ranks it |
| Citation precision and recall | Whether the answer cites the expected provisions and nothing unrelated |
| Refusal accuracy | Declines on unanswerable questions, answers the answerable ones |
| Faithfulness | An LLM judge checks each claim against the cited text. The judge is spot-checked by hand |
| Latency and cost | p50 and p95 per request, tokens per answer |

Every run writes a dated report to `backend/evals/results/`. The README shows the comparison table. Retrieval metrics need no LLM; answer metrics use LLM calls and cache the responses. Both run locally against the ingested database ([0006](decisions/0006-evals-run-locally.md)).

Strategies to compare, one change at a time:

1. Vector search, one chunk per § (baseline)
2. Chunks per odsek, and per § with the heading prepended
3. Hybrid search: keyword plus vector, merged with reciprocal rank fusion
4. Hybrid search plus a reranker
5. The Slovak keyword side: `simple` and `unaccent` against a Slovak stemmer or a lemmatised index

## Milestones

| | Outcome |
| --- | --- |
| M1 | Ingest the corpus, vector search, and a CLI that answers with citations |
| M2 | The eval set and the baseline numbers |
| M3 | Better retrieval (strategies 2 to 5) with the numbers for each step |
| M4 | FastAPI, the MCP server, tracing and cost tracking, Docker image and CI |
| M5 | The web UI, a public demo and a README with the architecture, the results and the failures |

## Deployment

On the home server, like the other self-hosted apps: `~/deploy/paragraf` with Docker Compose, the image from GHCR, nginx in front, and `paragraf.akoskappel.dev`. The demo gets a rate limit and Cloudflare Turnstile, because each question costs free-tier quota. The API container holds the embedding model (about 1 GB RAM with ONNX int8). Indexing runs locally as a one-off job, never in CI or on a schedule.

## Risks

- **Slovak keyword search:** Postgres has no Slovak stemmer, and Slovak inflection hurts plain keyword matching. Strategy 5 measures this.
- **Long provisions:** some § run to several pages. Splitting by odsek and keeping the parent § in the citation handles that.
- **Free-tier limits:** eval runs can exhaust daily quotas. Responses are cached and the eval set stays small.
- **Legal advice:** the UI and the README state that answers are not legal advice and always link to the source.
