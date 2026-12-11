"""Answers questions about Slovak law with citations to the exact provision."""

import argparse
import sys

import psycopg
from pydantic_ai.exceptions import ModelAPIError, UserError

from paragraf import db, evaluate, rerank, retrieval
from paragraf.answer import answer
from paragraf.embed import embed
from paragraf.ingest import ingest, law_names, load_corpus
from paragraf.llm import complete
from paragraf.slovlex import version_url

TOP_K = 8


def retrieve(
    question: str, k: int, strategy: retrieval.Strategy, names: dict[str, str]
) -> list[db.Hit]:
    def reranker(question: str, hits: list[db.Hit]) -> list[db.Hit]:
        return rerank.rerank(question, hits, names, complete)

    [vector] = embed([question])
    with db.connect() as conn:
        return retrieval.retrieve(conn, question, vector, k, strategy, reranker)


def source_link(hit: db.Hit) -> str:
    return f"{version_url(hit.chunk.law, hit.chunk.version.isoformat())}#{hit.chunk.anchor}"


def main() -> None:
    try:
        run()
    except psycopg.OperationalError as error:
        sys.exit(f"Cannot reach the database ({error}).\nStart it with: docker compose up -d")
    except UserError as error:
        sys.exit(f"{error}\nCommands that call the model need: uv run --env-file .env paragraf ...")
    except ModelAPIError as error:
        sys.exit(
            f"The model failed: {error}\n"
            "Free tiers are often busy or out of quota: retry later, or set PARAGRAF_MODEL."
        )


def run() -> None:
    parser = argparse.ArgumentParser(prog="paragraf", description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    ingest_cmd = commands.add_parser("ingest", help="download, embed and store the corpus")
    ingest_cmd.add_argument("laws", nargs="*", help="law numbers such as 108/2024 (default: all)")
    search = commands.add_parser("search", help="show the provisions closest to a question")
    search.add_argument("question")
    search.add_argument("-k", type=int, default=TOP_K)
    ask = commands.add_parser("ask", help="answer a question with citations")
    ask.add_argument("question")
    ask.add_argument("-k", type=int, default=TOP_K)
    run_eval = commands.add_parser("eval", help="run evals/questions.jsonl and write a report")
    run_eval.add_argument("--label", default="run", help="report name, e.g. baseline")
    run_eval.add_argument("--answers", action="store_true", help="also evaluate answers (LLM)")
    for command in (search, ask, run_eval):
        command.add_argument("--retrieval", choices=retrieval.STRATEGIES, default=retrieval.DEFAULT)
    args = parser.parse_args()

    if args.command == "eval":
        answer_k = TOP_K if args.answers else None
        path = evaluate.run(args.label, law_names(), args.retrieval, answer_k)
        print(path.read_text(encoding="utf-8").split("## Per question")[0].strip())
        print(f"\nReport: {path}")
        return

    if args.command == "ingest":
        corpus = load_corpus()
        unknown = set(args.laws) - {law.number for law in corpus}
        if unknown:
            parser.error(f"not in corpus.toml: {', '.join(sorted(unknown))}")
        ingest([law for law in corpus if not args.laws or law.number in args.laws])
        return

    names = law_names()
    hits = retrieve(args.question, args.k, args.retrieval, names)
    if args.command == "search":
        for hit in hits:
            print(f"{hit.score:.3f}  {names[hit.chunk.law]} {hit.chunk.label} {hit.chunk.heading}")
        return

    result = answer(args.question, hits, names, complete)
    if not result.text:
        print("The sources in the corpus do not answer this question.")
        return
    print(result.text, "\n")
    sources = {id(hit): n for n, hit in enumerate(hits, start=1)}
    for hit in result.citations:
        print(f"[{sources[id(hit)]}] {names[hit.chunk.law]}, {hit.chunk.label}: {source_link(hit)}")
