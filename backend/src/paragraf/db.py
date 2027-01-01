"""Chunk storage and vector search in PostgreSQL with pgvector."""

import os
from dataclasses import dataclass
from datetime import date

import numpy as np
import psycopg
from pgvector.psycopg import register_vector

DEFAULT_URL = "postgresql://paragraf:paragraf@127.0.0.1:5438/paragraf"


@dataclass(frozen=True)
class Chunk:
    law: str
    version: date
    anchor: str
    label: str
    heading: str
    text: str


@dataclass(frozen=True)
class Hit:
    chunk: Chunk
    score: float  # cosine similarity, 1 is identical


def connect() -> psycopg.Connection:
    conn = psycopg.connect(os.environ.get("DATABASE_URL", DEFAULT_URL))
    register_vector(conn)
    return conn


def replace_law(
    conn: psycopg.Connection, law: str, chunks: list[Chunk], embeddings: list[np.ndarray]
) -> None:
    """Replace every stored version of `law` with the given chunks, in one transaction."""
    with conn.transaction(), conn.cursor() as cur:
        cur.execute("DELETE FROM chunks WHERE law = %s", (law,))
        cur.executemany(
            "INSERT INTO chunks (law, version, anchor, label, heading, text, embedding)"
            " VALUES (%s, %s, %s, %s, %s, %s, %s)",
            [
                (c.law, c.version, c.anchor, c.label, c.heading, c.text, e)
                for c, e in zip(chunks, embeddings, strict=True)
            ],
        )


def stored_embeddings(conn: psycopg.Connection, law: str) -> list[tuple[Chunk, np.ndarray]]:
    rows = conn.execute(
        "SELECT law, version, anchor, label, heading, text, embedding FROM chunks"
        " WHERE law = %s AND embedding IS NOT NULL",
        (law,),
    ).fetchall()
    return [(Chunk(*row[:6]), row[6]) for row in rows]


def vector_search(conn: psycopg.Connection, embedding: np.ndarray, k: int) -> list[Hit]:
    """Nearest chunks by cosine similarity."""
    rows = conn.execute(
        "SELECT law, version, anchor, label, heading, text, 1 - (embedding <=> %s) AS score"
        " FROM chunks ORDER BY embedding <=> %s LIMIT %s",
        (embedding, embedding, k),
    ).fetchall()
    return [Hit(Chunk(*row[:6]), row[6]) for row in rows]


def get_chunk(conn: psycopg.Connection, law: str, anchor: str) -> Chunk | None:
    row = conn.execute(
        "SELECT law, version, anchor, label, heading, text FROM chunks"
        " WHERE law = %s AND anchor = %s",
        (law, anchor),
    ).fetchone()
    return Chunk(*row) if row else None


def keyword_search(conn: psycopg.Connection, question: str, k: int) -> list[Hit]:
    """Chunks sharing any word with the question, ranked by Postgres ts_rank.

    Words are OR-ed, because a natural-language question rarely has every word in one §.
    The question goes through the same 'simple' + unaccent pipeline as the stored text."""
    rows = conn.execute(
        """
        WITH q AS (
            SELECT to_tsquery('simple', string_agg(quote_literal(word), ' | ')) AS query
            FROM unnest(tsvector_to_array(to_tsvector('simple', immutable_unaccent(%s)))) word
        )
        SELECT law, version, anchor, label, heading, text, ts_rank(tsv, q.query, 1) AS score
        FROM chunks, q
        WHERE tsv @@ q.query
        ORDER BY score DESC
        LIMIT %s
        """,
        (question, k),
    ).fetchall()
    return [Hit(Chunk(*row[:6]), row[6]) for row in rows]
