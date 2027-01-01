"""HTTP API and web page: `uvicorn paragraf.api:app`. Endpoints are sync, so FastAPI runs
each in a worker thread while the embedding, the database and the LLM block."""

import logging
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from pathlib import Path
from typing import Annotated

import psycopg
from fastapi import Depends, FastAPI, Header, HTTPException, Query, Request
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
from fastmcp.utilities.lifespan import combine_lifespans
from pydantic import BaseModel, Field
from pydantic_ai.exceptions import AgentRunError, ContentFilterError

from paragraf import db, guard, language, retrieval, tracing
from paragraf.embed import embed
from paragraf.ingest import law_names, load_corpus
from paragraf.mcp_server import mcp
from paragraf.pipeline import ANSWER_K, TOP_K, ask, retrieve, source_link
from paragraf.slovlex import version_url

NAMES = law_names()
tracing.setup()


def without_query(record: logging.LogRecord) -> bool:
    """Keeps questions (/search?q=...) out of uvicorn's access log, which prints the address."""
    match record.args:
        case (client, method, str(path), *rest):
            record.args = (client, method, path.partition("?")[0], *rest)
    return True


logging.getLogger("uvicorn.access").addFilter(without_query)


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    embed(["warm-up"])  # loads the model now, not on the first request (downloads it once)
    yield


# Stateless: no MCP session state, so a restarted container serves an open client as is.
mcp_app = mcp.http_app(path="/", stateless_http=True)
app = FastAPI(
    title="Paragraf",
    summary=__doc__.splitlines()[0],
    lifespan=combine_lifespans(lifespan, mcp_app.lifespan),
)
app.mount("/mcp", mcp_app)


class Source(BaseModel):
    n: int = Field(description="Position among the retrieved sources; [n] in the answer")
    law: str
    law_name: str
    label: str
    heading: str
    url: str
    text: str


class Question(BaseModel):
    question: str = Field(min_length=3, max_length=1000)
    k: int = Field(ANSWER_K, ge=1, le=20, description="Sources given to the model")


class Law(BaseModel):
    number: str
    name: str
    version: str = Field(description="Date of the pinned version (ISO)")
    url: str


class AskResponse(BaseModel):
    answer: str | None = Field(description="None when the sources do not cover the question")
    citations: list[Source]
    language: str = Field(description="Language of the question and the answer: 'en' or 'sk'")


def to_source(n: int, hit: db.Hit) -> Source:
    chunk = hit.chunk
    return Source(
        n=n,
        law=chunk.law,
        law_name=NAMES[chunk.law],
        label=chunk.label,
        heading=chunk.heading,
        url=source_link(hit),
        text=chunk.text,
    )


@app.exception_handler(psycopg.OperationalError)
def database_down(request: Request, error: psycopg.OperationalError) -> JSONResponse:
    return JSONResponse({"detail": "The database is unavailable."}, status_code=503)


# Text Postgres cannot take, such as a NUL character in a hybrid search.
@app.exception_handler(psycopg.DataError)
def unsearchable(request: Request, error: psycopg.DataError) -> JSONResponse:
    return JSONResponse(
        {"detail": "The question has characters that cannot be searched."}, status_code=422
    )


@app.exception_handler(ContentFilterError)
def question_blocked(request: Request, error: ContentFilterError) -> JSONResponse:
    return JSONResponse(
        {"detail": "The language model declined this question. Try wording it differently."},
        status_code=400,
    )


# Every other failed run: the provider's errors, and output that never matched the schema.
@app.exception_handler(AgentRunError)
def model_down(request: Request, error: AgentRunError) -> JSONResponse:
    return JSONResponse(
        {"detail": "The language model is busy or out of quota. Try again later."},
        status_code=503,
    )


def checked_client(
    request: Request, x_turnstile_token: Annotated[str | None, Header()] = None
) -> str:
    """The client's address, once it passed the bot check."""
    client = request.client.host if request.client else "unknown"
    if not guard.turnstile_passed(x_turnstile_token, client):
        raise HTTPException(403, "The bot check failed. Reload the page and try again.")
    return client


Client = Annotated[str, Depends(checked_client)]


def count_question(client: str) -> None:
    """For endpoints that call the LLM: every call spends free-tier quota. Called in the
    endpoint, not as a dependency, which would also count requests that fail validation."""
    if reason := guard.limiter.refuse(client):
        raise HTTPException(429, reason)


# HEAD too: uptime monitors such as UptimeRobot check with it, and without it the request
# falls through to the web page mount and gets 404.
@app.api_route("/health", methods=["GET", "HEAD"])
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/config")
def config() -> dict[str, str | None]:
    """What the web page needs to know: the Turnstile site key, if the check is on."""
    return {"turnstile_site_key": guard.turnstile_site_key()}


@app.get("/laws")
def laws() -> list[Law]:
    return [
        Law(
            number=law.number,
            name=law.name,
            version=law.version.isoformat(),
            url=version_url(law.number, law.version.isoformat()),
        )
        for law in load_corpus()
    ]


@app.get("/search")
def search(
    client: Client,
    q: Annotated[str, Query(min_length=3, max_length=1000)],
    k: Annotated[int, Query(ge=1, le=20)] = TOP_K,
    strategy: retrieval.Strategy = retrieval.DEFAULT,
) -> list[Source]:
    count_question(client)
    hits = retrieve(q, k, strategy, NAMES)
    return [to_source(n, hit) for n, hit in enumerate(hits, start=1)]


@app.post("/ask")
def ask_question(client: Client, body: Question) -> AskResponse:
    count_question(client)
    hits, result = ask(body.question, body.k, NAMES)
    numbers = {id(hit): n for n, hit in enumerate(hits, start=1)}
    citations = [to_source(numbers[id(hit)], hit) for hit in result.citations]
    return AskResponse(
        answer=result.text or None,
        citations=citations,
        language=language.detect(body.question),
    )


# Last, so the API routes above take precedence over files of the same name. `web/` is the
# SvelteKit build (`pnpm build` in frontend/); without it the API runs and / is a 404.
web = StaticFiles(directory=Path(__file__).parent / "web", html=True, check_dir=False)
app.mount("/", web, name="web")
