# Paragraf – Backlog

Progress and open work, kept in the repo so every session starts with the same context. Features: `docs/features/`. Decisions: `docs/decisions/`.

**Status:** 📋 To do · 🚧 In progress · ✅ Done · ⛔ Dropped · 💡 Idea (not decided yet)
**Priority:** P1 = next up · P2 = soon · P3 = nice to have

Design and milestones: `docs/spec.md`. Commands and rules: `AGENTS.md`.

Snapshot 2026-12-02: M1 code done. Six laws pinned and ingested (1,567 provisions, one chunk per §, bge-m3 int8) into the dev database's `db-data` volume; `paragraf search` ranks the right § first on spot checks in Slovak and English. `paragraf ask` is written and unit-tested but not yet run against Gemini (needs `.env`, O-02). No GitHub remote yet.

Snapshot 2026-12-03: M2 eval set and runner done (P-02). Retrieval baseline: hit@5 0.94, MRR@10 0.83, weaker on Slovak questions. The answer baseline waits for `.env` (O-02).

---

## Owner only

| ID | Task | Notes |
| --- | --- | --- |
| O-01 | **Create the GitHub repository and push** | Added 2026-12-02. Public repo, e.g. `AkosKappel/paragraf`. Then check the first CI run. |
| O-02 | **Create `.env` with `GOOGLE_API_KEY`** | Added 2026-12-02. Copy `.env.example`; the Google AI Studio key portfolio-assistant uses works. Copying it from portfolio-assistant's `.dev.vars` was blocked for the agent, so the owner does this. Then P-01's last check can run. |

## Next up

| ID | Task | Priority | Status | Notes |
| --- | --- | --- | --- | --- |
| P-01 | **M1: ingest, vector search, CLI with citations** | P1 | 🚧 In progress | Added 2026-12-02. Done: pinned versions, ingest, search, `ask` with citation checks (unit-tested). **Left:** run `uv run --env-file .env paragraf ask` on a few questions once O-02 is done, including one the corpus cannot answer, and check that `google:gemini-3.8-flash` is on the free tier (else `PARAGRAF_MODEL=google:gemini-3.5-flash-lite`). Then mark M1 done. |
| P-06 | **Faster ingest** | P2 | 📋 To do | Added 2026-12-02. The full run took 88 min at about 4 cores (3 to 4 s per §; long § dominate, 1,024-token limit, int8 bge-m3 large). Options: chunks per odsek (spec strategy 2, shorter inputs), `MAX_TOKENS` 512, length-sorted batches (tried on one law, all its § were long so no gain shown). Decide with M3, measure time and hit rate together. |
| P-02 | **M2: eval set and baseline** | P1 | 🚧 In progress | Added 2026-12-02. 2026-12-03: 57 questions in `evals/questions.jsonl` (28 sk, 29 en, 10 unanswerable), `paragraf eval` with hit@1/5, MRR@10, refusal accuracy, citation precision and recall, per-language split ([evaluation](features/evaluation.md)). Runs locally, not in CI ([0006](decisions/0006-evals-run-locally.md)). Retrieval baseline 2026-12-03: hit@1 0.74, hit@5 0.94, MRR@10 0.83; Slovak questions lower than English (hit@5 0.87 / 1.00). The run takes about 1 minute and 1 GB RAM. **Left:** the answer baseline (`uv run --env-file .env paragraf eval --answers --label baseline`) after O-02, then mark M2 done. Faithfulness and latency move to M4. |
| P-03 | **M3: better retrieval** | P2 | 📋 To do | Added 2026-12-02. Strategies 2 to 5 in the spec, one at a time, numbers for each. |
| P-04 | **M4: API, MCP, tracing, Docker** | P2 | 📋 To do | Added 2026-12-02. FastAPI, FastMCP tools, OpenTelemetry to Langfuse Cloud, image to GHCR. |
| P-05 | **M5: UI, demo, README** | P3 | 📋 To do | Added 2026-12-02. Answer next to the cited text, Turnstile and rate limit, `paragraf.akoskappel.dev`, infra docs. |

## Ideas

| ID | Task | Priority | Status | Notes |
| --- | --- | --- | --- | --- |
| I-01 | **Answer for a past date** | P3 | 💡 Idea | Added 2026-12-02. Slov-Lex keeps every version, so "what did § X say in 2020" is possible. |

---

## Archive

| ID | Task | Status | Notes |
| --- | --- | --- | --- |
| P-07 | **Quoted § from amended laws** | ✅ Done | 2026-12-02. The Consumer Protection Act quoted 65 Civil Code § inside `citat` blocks, and search returned them as its own. The parser now skips § inside `citat`; test added. |
| P-00 | **Spec and scaffold** | ✅ Done | 2026-12-02. `7760bde`. Licence checked: Act 185/2015 § 5 b) excludes law text from copyright; Slov-Lex robots.txt allows crawling. |
