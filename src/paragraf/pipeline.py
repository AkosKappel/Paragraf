"""The query path shared by the CLI and the API."""

from paragraf import db, rerank, retrieval
from paragraf.embed import embed
from paragraf.llm import complete
from paragraf.slovlex import version_url

TOP_K = 8


def retrieve(
    question: str, k: int, strategy: retrieval.Strategy, names: dict[str, str]
) -> list[db.Hit]:
    def reranker(question: str, hits: list[db.Hit]) -> list[db.Hit]:
        return rerank.rerank_or_keep(question, hits, names, complete)

    [vector] = embed([question])
    with db.connect() as conn:
        return retrieval.retrieve(conn, question, vector, k, strategy, reranker)


def source_link(hit: db.Hit) -> str:
    return f"{version_url(hit.chunk.law, hit.chunk.version.isoformat())}#{hit.chunk.anchor}"
