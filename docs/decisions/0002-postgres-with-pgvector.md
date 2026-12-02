# 0002: PostgreSQL with pgvector for vector and keyword search

*Status: Accepted · Date: 2026-12-02*

## Context

Retrieval needs vector search now and keyword search for the hybrid strategy later. The corpus is small: a few thousand provisions.

## Options

- **PostgreSQL with pgvector:** vectors and full-text search in one database, which the home server already runs for other apps. No Slovak stemmer is built in.
- **Qdrant:** a dedicated vector database with sparse vectors for hybrid search, but one more service to run and learn, for a corpus that fits in memory many times over.
- **In-memory index (numpy, FAISS):** the least code, but no keyword search and nothing that carries over to a production setup.

## Decision

PostgreSQL 18 with pgvector. Exact search, no vector index, until the corpus makes queries slow.

## Consequences

- One service for development and production. Hybrid search is plain SQL, so each strategy is easy to read and compare.
- Slovak keyword search starts with the `simple` configuration and `unaccent`. Spec strategy 5 measures what that loses.
- An HNSW index is a one-line change if the corpus grows.
