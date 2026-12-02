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


def search(conn: psycopg.Connection, embedding: np.ndarray, k: int) -> list[Hit]:
    rows = conn.execute(
        "SELECT law, version, anchor, label, heading, text, 1 - (embedding <=> %s) AS score"
        " FROM chunks ORDER BY embedding <=> %s LIMIT %s",
        (embedding, embedding, k),
    ).fetchall()
    return [Hit(Chunk(*row[:6]), row[6]) for row in rows]
