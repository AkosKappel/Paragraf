# Paragraf

Paragraf answers questions about Slovak law, in Slovak or English, and cites the exact provision for every claim. When the cited text does not support an answer, it says so instead of guessing. It is a retrieval-augmented generation (RAG) project that puts evaluation first: every change to retrieval or prompting is measured against a hand-written question set.

Answers are not legal advice. Every citation links to the official text on [Slov-Lex](https://www.slov-lex.sk).

Status: in development. The design, the evaluation plan and the milestones are in [docs/spec.md](docs/spec.md).

## Development

Requires [uv](https://docs.astral.sh/uv/) and Docker.

```bash
uv sync
uv run pytest
uv run ruff check && uv run ruff format --check
docker compose up -d   # PostgreSQL 18 with pgvector on localhost:5438
```

The laws in the corpus and their pinned versions are listed in [corpus.toml](corpus.toml).

## License

[MIT](LICENSE). The law texts come from Slov-Lex and are not protected by copyright (Act 185/2015, § 5 b).
