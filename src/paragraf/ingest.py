"""Download the laws in corpus.toml, split them into chunks, embed and store them."""

import tomllib
import urllib.request
from dataclasses import dataclass
from datetime import date
from pathlib import Path

from paragraf import db
from paragraf.embed import embed
from paragraf.slovlex import parse_provisions, version_url

CORPUS = Path("corpus.toml")
DOWNLOADS = Path("data/slovlex")
USER_AGENT = "paragraf/0.1"


@dataclass(frozen=True)
class Law:
    number: str  # "185/2015"
    name: str
    version: date


def load_corpus(path: Path = CORPUS) -> list[Law]:
    with path.open("rb") as f:
        laws = tomllib.load(f)["law"]
    return [Law(law["number"], law["name"], date.fromisoformat(law["version"])) for law in laws]


def law_names(path: Path = CORPUS) -> dict[str, str]:
    return {law.number: law.name for law in load_corpus(path)}


def download(law: Law) -> str:
    """The law's HTML, fetched once and then read from DOWNLOADS."""
    path = DOWNLOADS / f"{law.number.replace('/', '-')}_{law.version}.html"
    if not path.exists():
        request = urllib.request.Request(
            version_url(law.number, law.version.isoformat()), headers={"User-Agent": USER_AGENT}
        )
        with urllib.request.urlopen(request, timeout=60) as response:
            html = response.read()
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(html)
    return path.read_text(encoding="utf-8")


def chunks_for(law: Law) -> list[db.Chunk]:
    return [
        db.Chunk(law.number, law.version, p.anchor, p.label, p.heading, p.text)
        for p in parse_provisions(download(law))
    ]


def embedding_text(law_name: str, chunk: db.Chunk) -> str:
    """What gets embedded: the law's name and the § heading carry meaning the text often lacks."""
    title = " ".join(filter(None, [law_name, chunk.label, chunk.heading]))
    return f"{title}\n{chunk.text}"


def ingest(laws: list[Law]) -> None:
    with db.connect() as conn:
        for law in laws:
            chunks = chunks_for(law)
            embeddings = embed(embedding_text(law.name, c) for c in chunks)
            db.replace_law(conn, law.number, chunks, embeddings)
            print(f"{law.number} {law.name} ({law.version}): {len(chunks)} provisions")
