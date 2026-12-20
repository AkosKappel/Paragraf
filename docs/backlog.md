# Paragraf – Backlog

Progress and open work, kept in the repo so every session starts with the same context. Features: `docs/features/`. Decisions: `docs/decisions/`.

**Status:** 📋 To do · 🚧 In progress · ✅ Done · ⛔ Dropped · 💡 Idea (not decided yet)
**Priority:** P1 = next up · P2 = soon · P3 = nice to have

Design and milestones: `docs/spec.md`. Commands and rules: `AGENTS.md`.

Snapshot 2026-12-02: M1 code done. Six laws pinned and ingested (1,567 provisions, one chunk per §, bge-m3 int8) into the dev database's `db-data` volume; `paragraf search` ranks the right § first on spot checks in Slovak and English. `paragraf ask` is written and unit-tested but not yet run against Gemini (needs `.env`, O-02). No GitHub remote yet.

Snapshot 2026-12-03: M2 eval set and runner done (P-02). Retrieval baseline: hit@5 0.94, MRR@10 0.83, weaker on Slovak questions. The answer baseline waits for `.env` (O-02).

Snapshot 2026-12-11: M1 and M2 done. M3: hybrid measured worse and kept opt-in; LLM reranker over the vector top 20 is the default. Eval set grown to 82 questions in five kinds: rerank hit@1 0.94 overall, but 0.70 on everyday wording, where the right § can fall outside the 20 candidates. Next: a bigger candidate pool or query rewriting. No GitHub remote yet.

Snapshot 2026-12-15: M4 part 1 done: HTTP API, Docker image, CI image build; the reranker falls back to vector order. P-09 fixed: answers now follow the question's language (0.53 to 0.98). MCP tools added (stdio and `/mcp/`). Tracing added (off until Langfuse keys, O-03). Fallback model for reranking (not answers: it invented answers to out-of-corpus questions). M5 started: the web page with limits and optional Turnstile. Next: deploy and README. No GitHub remote yet.

Snapshot 2026-12-16: published at [AkosKappel/Paragraf](https://github.com/AkosKappel/Paragraf) (O-01). M1, M2 and M4 are done apart from an optional answer fallback. Open: the public demo (P-05) and better search for everyday wording (P-03).

Snapshot 2026-12-20: the repository is split into `backend/` (Python) and `frontend/` (SvelteKit 3, prerendered, [0013](decisions/0013-sveltekit-prerendered-web-page.md)). The web page has English and Slovak versions, an accessibility pass, search metadata and a redesign; CI checks and builds both parts. Open: the public demo (P-05) and better search for everyday wording (P-03).

---

## Owner only

| ID | Task | Notes |
| --- | --- | --- |
| O-03 | **Create a Langfuse project and add its keys** | Added 2026-12-15. Free Langfuse Cloud project (EU), then `LANGFUSE_PUBLIC_KEY` and `LANGFUSE_SECRET_KEY` in `.env`. Tracing stays off until then. |
| O-04 | **Create a Cloudflare Turnstile widget** | Added 2026-12-15. For `paragraf.akoskappel.dev`; its site key and secret go into `~/deploy/paragraf/.env` as `TURNSTILE_SITE_KEY` and `TURNSTILE_SECRET_KEY`, then `docker compose up -d` there. |
| O-05 | **Put the demo online** | Added 2026-12-20. The stack runs locally (P-05). Create the tunnel and the DNS record `paragraf.akoskappel.dev`, add a production `GOOGLE_API_KEY`, then check the public page. Steps in `infra/open-items.md` (paragraf: go live). |

## Next up

| ID | Task | Priority | Status | Notes |
| --- | --- | --- | --- | --- |
| P-06 | **Faster ingest** | P2 | 📋 To do | Added 2026-12-02. The full run took 88 min at about 4 cores (3 to 4 s per §; long § dominate, 1,024-token limit, int8 bge-m3 large). Options: chunks per odsek (spec strategy 2, shorter inputs), `MAX_TOKENS` 512, length-sorted batches (tried on one law, all its § were long so no gain shown). Decide with M3, measure time and hit rate together. |
| P-03 | **M3: better retrieval** | P1 | 🚧 In progress | Added 2026-12-02. 2026-12-11: hybrid search measured worse, kept opt-in ([0007](decisions/0007-hybrid-search-off-by-default.md)). LLM reranker over the vector top 20 is the new default: hit@1 0.74 → 0.98, MRR 0.83 → 0.99, refusal accuracy 0.95 → 1.00, citation recall 0.93 → 0.99, at one more Flash-Lite call (about 13k tokens, 2 to 5 s) per question ([0009](decisions/0009-llm-reranker-by-default.md)). The local cross-encoder `bge-reranker-v2-m3` took 145 to 200 s per question on the CPU, rejected. 2026-12-11, after P-08: everyday wording is the weak spot (rerank hit@1 0.70, vector 0.20); both misses are § outside the vector top 20. **Next:** (a) 50 rerank candidates instead of 20 (would reach `ev-05`, costs a longer prompt); (b) rewrite the question into legal Slovak terms with the LLM before embedding (needed for `ev-07`, where "lent money to a friend" has to become premlčanie); measure each on the everyday kind. Then answering from the vector top 20 without reranking, as the cheaper alternative. |
| P-04 | **M4: API, MCP, tracing, Docker** | P1 | 🚧 In progress | Added 2026-12-02. FastAPI, FastMCP tools, OpenTelemetry to Langfuse Cloud, image to GHCR. 2026-12-11: add a fallback provider for 503 spells (e.g. Groq; needs `GROQ_API_KEY`), fall back to vector order when the reranker fails, and faithfulness and latency metrics. 2026-12-15, part 1 done: FastAPI app (`/health`, `/search`, `/ask`, 503 on model or database failure), reranker falls back to vector order in live requests, `pipeline.py` shared with the CLI, Dockerfile (660 MB, model downloaded into a volume, [0010](decisions/0010-model-downloaded-into-a-volume.md)), CI builds the image and pushes it to GHCR from `main`. Checked: the container answered from the dev database, about 1 GB RAM. 2026-12-15, part 2 done: MCP tools `list_laws`, `search_law` (vector, no key needed), `get_provision`, over stdio (`paragraf mcp`) and at `/mcp/` on the API; `follow_reference` dropped (see `docs/features/mcp.md`). Checked with a FastMCP client over both transports. 2026-12-15, part 3 done: OpenTelemetry traces (span per step, LLM spans with tokens through Pydantic AI), to Langfuse or any OTLP endpoint, off unless configured; checked against a local OTLP receiver. 2026-12-15, part 4 done: fallback model `gemini-3.1-flash-lite` for reranking only; it failed the refusal check for answers (0 of 4 near misses refused), so answers have none ([0012](decisions/0012-fallback-model-for-reranking-only.md)). 2026-12-16: the eval records tokens and seconds per LLM call (cached with the response) and reports them; `--cache DIR` measures with fresh calls. A first measuring run used up the free tier's 500 requests a day; the demo's daily cap dropped from 300 to 200 questions to stay under it. 2026-12-16, measured with fresh calls: rerank 16,100 input tokens and 1.5 s median, answer 7,100 tokens and 1.7 s; quality numbers matched the cached run (the run took an hour of 503 retries). **Next:** an answer fallback from another provider (Groq) if one passes the refusal eval. M4 is otherwise done. |
| P-05 | **M5: UI, demo, README** | P1 | 🚧 In progress | Added 2026-12-02. Answer next to the cited text, Turnstile and rate limit, `paragraf.akoskappel.dev`, infra docs. 2026-12-15, part 1 done: web page served by the API (answer next to the cited §, highlighter on citations, not-found and error states; checked at desktop and phone width), per-address and daily limits, optional Turnstile, live LLM calls retry a busy model after 2 and 5 s. 2026-12-20, part 2 done: English and Slovak interface, accessibility pass (status announcements, focus on the answer, `lang` on Slovak text, toggles, forced colors), dark palette, self-hosted fonts, shareable `?q=` links, search metadata (Open Graph image, JSON-LD, robots.txt, sitemap); checked with mocked API answers at desktop and phone width ([web](features/web.md)). The README screenshots still show the old page. 2026-12-20, part 3 done: redesign around cards, a search box and a loading skeleton; the page rebuilt as a prerendered SvelteKit 3 app (English at `/`, Slovak at `/sk/`, [0013](decisions/0013-sveltekit-prerendered-web-page.md)); the repository split into `backend/` and `frontend/`. Checked against the live API: an answer, a refusal, the language switch and the Slovak browser redirect. Retake the README screenshots after the next UI changes. 2026-12-20, part 4 done: deployed on the home server from `~/deploy/paragraf` (app, pgvector database, nginx on local port 8089, image `sha-b6ad0c1`); the corpus copied from the dev database with `pg_dump` and `pg_restore` (1,567 rows) instead of an ingest; infra docs in `infra/apps/paragraf/`. The read-only container needed `HF_HOME` on the model volume for the first model download; the app uses 1.2 GB after a question (limit 2 GB). Checked locally: `/health`, `/`, `/sk/`, `/laws`, a search and a real answer, and the visitor address passed through nginx. **Next (owner):** tunnel and DNS record, Turnstile keys (O-04), a production `GOOGLE_API_KEY`, then a public check; add the demo link to the README once public. 2026-12-15: README rewritten (architecture, eval results, what did not work, usage); add the demo link once deployed. |

## Ideas

| ID | Task | Priority | Status | Notes |
| --- | --- | --- | --- | --- |
| I-01 | **Answer for a past date** | P3 | 💡 Idea | Added 2026-12-02. Slov-Lex keeps every version, so "what did § X say in 2020" is possible. |

---

## Archive

| ID | Task | Status | Notes |
| --- | --- | --- | --- |
| O-01 | **Create the GitHub repository and push** | ✅ Done | 2026-12-16. Public repository created by the owner; README got screenshots and badges. |
| P-02 | **M2: eval set and baseline** | ✅ Done | 2026-12-11. 57 questions (28 sk, 29 en, 10 unanswerable), `paragraf eval` with retrieval and answer metrics ([evaluation](features/evaluation.md)), runs locally ([0006](decisions/0006-evals-run-locally.md)). Retrieval baseline (2026-12-03): hit@1 0.74, hit@5 0.94, MRR@10 0.83. Answer baseline (2026-12-11, `gemini-3.5-flash-lite`): refusal accuracy 0.95, citation precision 0.84, recall 0.93; all 10 unanswerable questions refused. Gemini 3.8 Flash allows only 20 free requests a day, so Flash-Lite became the default ([0008](decisions/0008-flash-lite-as-default-model.md)). The eval runner retries 503 and per-minute 429 responses. Faithfulness and latency move to M4. |
| P-09 | **Answers ignore the question's language** | ✅ Done | 2026-12-15. New eval metric "answer language": 0.53 before (English 0.09). Repeating the rule after the question gave 0.24 for English, a model-named language field 0.00; detecting the language in code and ending the prompt with "Write the answer in English." gave 0.98 (English 0.97), other metrics unchanged. [0011](decisions/0011-answer-language-named-in-the-prompt.md). |
| P-08 | **Harder eval questions** | ✅ Done | 2026-12-11. 25 questions in four kinds (10 everyday, 6 multi, 5 near-miss with 4 unanswerable, 4 by-number), expected § read from the law text; 82 in all. Reports now have a column per kind. Vector hit@1 on everyday questions is 0.20, rerank 0.70; all other new kinds 1.00 with rerank. **Owner:** review the 25 new lines in `backend/evals/questions.jsonl` (wording and expected §). |
| P-01 | **M1: ingest, vector search, CLI with citations** | ✅ Done | 2026-12-11. First live `ask` (probation period) answered correctly from Labour Code § 45 with a working Slov-Lex link. `gemini-3.8-flash` works on the free tier, but on 2026-12-11 both it and `gemini-3.5-flash-lite` returned 503 "high demand" for a while; the CLI now prints a short hint instead of a traceback (also for a stopped database). |
| O-02 | **Create `.env` with `GOOGLE_API_KEY`** | ✅ Done | 2026-12-11, by the owner. Only `GOOGLE_API_KEY`; no fallback provider key yet. |
| P-07 | **Quoted § from amended laws** | ✅ Done | 2026-12-02. The Consumer Protection Act quoted 65 Civil Code § inside `citat` blocks, and search returned them as its own. The parser now skips § inside `citat`; test added. |
| P-00 | **Spec and scaffold** | ✅ Done | 2026-12-02. `7760bde`. Licence checked: Act 185/2015 § 5 b) excludes law text from copyright; Slov-Lex robots.txt allows crawling. |
