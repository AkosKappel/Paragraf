"""Answers questions about Slovak law with citations to the exact provision."""

import argparse
import sys
from datetime import date
from pathlib import Path

import psycopg
from pydantic_ai.exceptions import ModelAPIError, UserError

from paragraf import evaluate, retrieval, tracing
from paragraf.ingest import ingest, law_names, load_corpus, outdated
from paragraf.pipeline import ANSWER_K, TOP_K, ask, retrieve, source_link


def main() -> None:
    tracing.setup()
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
    ingest_cmd.add_argument(
        "--fresh",
        action="store_true",
        help="embed every provision again, needed after changing the embedding model",
    )
    commands.add_parser("outdated", help="list laws with a newer version in force, exit 1 if any")
    search = commands.add_parser("search", help="show the provisions closest to a question")
    search.add_argument("question")
    search.add_argument("-k", type=int, default=TOP_K)
    ask_cmd = commands.add_parser("ask", help="answer a question with citations")
    ask_cmd.add_argument("question")
    ask_cmd.add_argument("-k", type=int, default=ANSWER_K)
    run_eval = commands.add_parser("eval", help="run evals/questions.jsonl and write a report")
    run_eval.add_argument("--label", default="run", help="report name, e.g. baseline")
    run_eval.add_argument("--answers", action="store_true", help="also evaluate answers (LLM)")
    run_eval.add_argument(
        "--cache", type=Path, default=evaluate.CACHE, help="response cache (default: %(default)s)"
    )
    run_eval.add_argument("--judge", action="store_true", help="check answers for unbacked claims")
    run_eval.add_argument("-k", type=int, default=ANSWER_K, help="sources per answer")
    commands.add_parser("mcp", help="serve the MCP tools over stdio")
    for command, default in (
        (search, retrieval.DEFAULT),
        (ask_cmd, retrieval.ANSWER_DEFAULT),
        (run_eval, retrieval.ANSWER_DEFAULT),
    ):
        command.add_argument("--retrieval", choices=retrieval.STRATEGIES, default=default)
    args = parser.parse_args()
    if args.command == "eval" and args.judge and not args.answers:
        parser.error("--judge needs --answers")

    if args.command == "eval":
        answer_k = args.k if args.answers else None
        path = evaluate.run(
            args.label, law_names(), args.retrieval, answer_k, args.cache, args.judge
        )
        print(path.read_text(encoding="utf-8").split("## Per question")[0].strip())
        print(f"\nReport: {path}")
        return

    if args.command == "mcp":
        from paragraf.mcp_server import mcp

        mcp.run(show_banner=False)  # stdout is the protocol channel
        return

    if args.command == "ingest":
        corpus = load_corpus()
        unknown = set(args.laws) - {law.number for law in corpus}
        if unknown:
            parser.error(f"not in corpus.toml: {', '.join(sorted(unknown))}")
        ingest([law for law in corpus if not args.laws or law.number in args.laws], args.fresh)
        return

    if args.command == "outdated":
        newer = outdated(load_corpus(), date.today())
        for law, version in newer:
            print(f"{law.number} {law.name}: pinned {law.version}, in force {version}")
        sys.exit(1 if newer else 0)

    names = law_names()
    if args.command == "search":
        for hit in retrieve(args.question, args.k, args.retrieval, names):
            print(f"{hit.score:.3f}  {names[hit.chunk.law]} {hit.chunk.label} {hit.chunk.heading}")
        return

    hits, result = ask(args.question, args.k, names, args.retrieval)
    if not result.text:
        print("The sources in the corpus do not answer this question.")
        return
    print(result.text, "\n")
    sources = {id(hit): n for n, hit in enumerate(hits, start=1)}
    for hit in result.citations:
        print(f"[{sources[id(hit)]}] {names[hit.chunk.law]}, {hit.chunk.label}: {source_link(hit)}")
