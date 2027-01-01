"""MCP tools for agents: `paragraf mcp` over stdio, or `/mcp` on the API over HTTP.

The calling agent is itself a language model, so `search_law` returns the vector top k
without the LLM reranker: no API key, no quota, and the agent judges relevance itself."""

import re
from typing import Annotated

from fastmcp import FastMCP
from fastmcp.exceptions import ToolError
from pydantic import BaseModel, Field

from paragraf import db
from paragraf.embed import embed
from paragraf.ingest import law_names, load_corpus
from paragraf.pipeline import source_link
from paragraf.slovlex import version_url

# Long § run to pages; search results carry a preview and get_provision the full text.
PREVIEW_CHARS = 1500
# As for questions to the API: embedding time grows with the length.
MAX_QUERY_CHARS = 1000
# "311/2001" and "§ 52a" are far shorter. Unbounded, a long run of spaces keeps the § pattern
# below busy for seconds, and the whole server with it.
MAX_REFERENCE_CHARS = 20
NAMES = law_names()

mcp = FastMCP(
    "Paragraf",
    instructions=(
        "Search and read Slovak laws (official text from Slov-Lex). Search in Slovak or English,"
        " read the full provisions you rely on, and cite them by law and § with their URL."
    ),
    # A database error names the host and the user. ToolError and refused arguments still come
    # through, since they tell the caller what to change.
    mask_error_details=True,
)


class Law(BaseModel):
    number: str = Field(description="Collection number, e.g. 311/2001")
    name: str
    version: str = Field(description="Date of the pinned version (ISO)")
    url: str


class Provision(BaseModel):
    law: str
    law_name: str
    section: str = Field(description="The § label, e.g. § 52")
    heading: str
    url: str
    text: str
    truncated: bool = Field(False, description="True when text is a preview of a longer §")


def to_provision(chunk: db.Chunk, preview: bool) -> Provision:
    cut = preview and len(chunk.text) > PREVIEW_CHARS
    return Provision(
        law=chunk.law,
        law_name=NAMES[chunk.law],
        section=chunk.label,
        heading=chunk.heading,
        url=source_link(db.Hit(chunk, 0.0)),
        text=chunk.text[:PREVIEW_CHARS] + " …" if cut else chunk.text,
        truncated=cut,
    )


@mcp.tool
def list_laws() -> list[Law]:
    """The laws in the corpus, each pinned to one version."""
    return [
        Law(
            number=law.number,
            name=law.name,
            version=law.version.isoformat(),
            url=version_url(law.number, law.version.isoformat()),
        )
        for law in load_corpus()
    ]


@mcp.tool
def search_law(
    query: Annotated[str, Field(max_length=MAX_QUERY_CHARS)], k: int = 8
) -> list[Provision]:
    """Provisions closest in meaning to the query, best first. Long ones are cut to a
    preview: read them in full with get_provision."""
    if not 1 <= k <= 20:
        raise ToolError("k must be between 1 and 20")
    [vector] = embed([query])
    with db.connect() as conn:
        hits = db.vector_search(conn, vector, k)
    return [to_provision(hit.chunk, preview=True) for hit in hits]


@mcp.tool
def get_provision(
    law: Annotated[str, Field(max_length=MAX_REFERENCE_CHARS)],
    section: Annotated[str, Field(max_length=MAX_REFERENCE_CHARS)],
) -> Provision:
    """The full text of one §. `law` is a number from list_laws, e.g. 311/2001; `section`
    is the § number, e.g. "52", "52a" or "§ 52"."""
    match = re.fullmatch(r"\s*§?\s*(\d+[a-z]*)\s*", section)
    if not match:
        raise ToolError(f"Not a § number: {section!r}. Use e.g. '52' or '52a'.")
    with db.connect() as conn:
        chunk = db.get_chunk(conn, law, f"paragraf-{match[1]}")
    if chunk is None:
        raise ToolError(f"No § {match[1]} in law {law}. list_laws gives the law numbers.")
    return to_provision(chunk, preview=False)
