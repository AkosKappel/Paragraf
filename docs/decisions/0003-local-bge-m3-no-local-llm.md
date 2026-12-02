# 0003: bge-m3 embeddings run locally as int8 ONNX; no local LLM

*Status: Accepted · Date: 2026-12-02*

## Context

Questions and law text are in Slovak and English, so the embedding model has to be multilingual. Queries must be embedded with the same model as the corpus. The production machine is the home server, a CPU-only WSL instance with about 10 GB of RAM shared with other live apps.

## Options

- **bge-m3 run locally:** strong multilingual retrieval, open weights, 1024 dimensions. In full precision it is about 2.3 GB; the int8 ONNX export (`Xenova/bge-m3`, `onnx/model_int8.onnx`) is about 570 MB and runs without PyTorch.
- **multilingual-e5-large:** packaged in fastembed already, but needs query and passage prefixes and is weaker than bge-m3 on multilingual benchmarks.
- **Hosted embeddings:** no model on the server, but every query depends on a free-tier quota, and the corpus would have to be re-embedded if the provider changed its model.
- **A local LLM:** would not fit next to the live apps and would answer worse than free hosted models.

## Decision

bge-m3 as int8 ONNX through fastembed's custom model support (CLS pooling, normalised), 4 threads. Answers come from hosted LLMs ([0004](0004-free-tier-llms-through-pydantic-ai.md)).

## Consequences

- The Docker image stays small (no PyTorch). The API container holds the model, about 1 GB of RAM.
- Indexing runs on the CPU as a one-off job, never in CI.
- int8 loses a little quality against full precision. The eval can compare the two if retrieval numbers look low.
