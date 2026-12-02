# Paragraf – Backlog

Progress and open work, kept in the repo so every session starts with the same context. Features: `docs/features/`. Decisions: `docs/decisions/`.

**Status:** 📋 To do · 🚧 In progress · ✅ Done · ⛔ Dropped · 💡 Idea (not decided yet)
**Priority:** P1 = next up · P2 = soon · P3 = nice to have

Design and milestones: `docs/spec.md`. Commands and rules: `AGENTS.md`.

Snapshot 2026-12-02: scaffold committed (`7760bde`): spec, uv project, Slov-Lex parser with tests, dev Postgres with pgvector, CI workflow. No GitHub remote yet. M1 in progress.

---

## Owner only

| ID | Task | Notes |
| --- | --- | --- |
| O-01 | **Create the GitHub repository and push** | Added 2026-12-02. Public repo, e.g. `AkosKappel/paragraf`. Then check the first CI run. |

## Next up

| ID | Task | Priority | Status | Notes |
| --- | --- | --- | --- | --- |
| P-01 | **M1: ingest, vector search, CLI with citations** | P1 | 🚧 In progress | Added 2026-12-02. Pin versions, ingest the six laws, bge-m3 embeddings, `paragraf search` and `paragraf ask`. |
| P-02 | **M2: eval set and baseline** | P1 | 📋 To do | Added 2026-12-02. ~50 questions (half Slovak, half English, ~10 unanswerable) in `evals/questions.jsonl`; hit rate @5, MRR, citation precision and recall, refusal accuracy. Write the questions from the law text, not from what the system finds. |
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
| P-00 | **Spec and scaffold** | ✅ Done | 2026-12-02. `7760bde`. Licence checked: Act 185/2015 § 5 b) excludes law text from copyright; Slov-Lex robots.txt allows crawling. |
