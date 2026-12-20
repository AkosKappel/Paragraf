# 0006: Evaluation runs locally, not in CI

*Status: Accepted · Date: 2026-12-03*

## Context

The spec planned retrieval metrics in CI, since they need no LLM. They do need the embedded corpus: ingesting it takes about 90 minutes of CPU, and the workspace rules keep ingestion out of CI.

## Options

- **Ingest in CI:** 90 minutes per run on a shared runner, and the model download each time.
- **Ship a database dump to CI:** about 1,567 vectors of 1,024 floats plus text, a few tens of MB that change with every chunking experiment, and the embedder is still needed for the questions.
- **Run locally and commit the reports:** every run leaves a dated report in `backend/evals/results/`, so the history is in git.

## Decision

`paragraf eval` runs locally against the dev database. Reports and cached model responses are committed. CI runs the metric unit tests and checks that the question set is well formed.

## Consequences

- A retrieval change is only as checked as the report committed with it. Commit the report together with the change.
- Revisit when the corpus is small enough to ingest in CI, or when a hosted database holds a stable copy.
