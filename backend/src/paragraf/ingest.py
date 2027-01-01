"""Download the laws in corpus.toml, split them into chunks, embed and store them."""

import tomllib
import urllib.request
from dataclasses import dataclass
from datetime import date
from pathlib import Path

import numpy as np

from paragraf import db
from paragraf.embed import embed
from paragraf.slovlex import index_url, parse_provisions, version_in_force, version_url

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


def fetch(url: str) -> bytes:
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(request, timeout=60) as response:
        return response.read()


def download(law: Law) -> str:
    """The law's HTML, fetched once and then read from DOWNLOADS."""
    path = DOWNLOADS / f"{law.number.replace('/', '-')}_{law.version}.html"
    if not path.exists():
        html = fetch(version_url(law.number, law.version.isoformat()))
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(html)
    return path.read_text(encoding="utf-8")


def outdated(laws: list[Law], today: date) -> list[tuple[Law, date]]:
    """Laws whose pinned version is not the one in force, with the version that is."""
    current = [
        (law, version_in_force(fetch(index_url(law.number)).decode(), today)) for law in laws
    ]
    return [(law, version) for law, version in current if version != law.version]


def chunks_for(law: Law) -> list[db.Chunk]:
    return [
        db.Chunk(law.number, law.version, p.anchor, p.label, p.heading, p.text)
        for p in parse_provisions(download(law))
    ]


def embedding_text(law_name: str, chunk: db.Chunk) -> str:
    """What gets embedded: the law's name and the § heading carry meaning the text often lacks."""
    title = " ".join(filter(None, [law_name, chunk.label, chunk.heading]))
    return f"{title}\n{chunk.text}"


def embed_changed(texts: list[str], known: dict[str, np.ndarray]) -> list[np.ndarray]:
    """Embeddings for `texts` in order, computing only those not in `known`."""
    new = [text for text in dict.fromkeys(texts) if text not in known]
    embeddings = known | dict(zip(new, embed(new), strict=True)) if new else known
    return [embeddings[text] for text in texts]


def ingest(laws: list[Law], fresh: bool = False) -> None:
    """Store the laws. Unchanged provisions keep their embedding unless `fresh`."""
    with db.connect() as conn:
        for law in laws:
            chunks = chunks_for(law)
            texts = [embedding_text(law.name, c) for c in chunks]
            stored = [] if fresh else db.stored_embeddings(conn, law.number)
            known = {embedding_text(law.name, c): e for c, e in stored}
            db.replace_law(conn, law.number, chunks, embed_changed(texts, known))
            embedded = len(set(texts) - known.keys())
            print(
                f"{law.number} {law.name} ({law.version}): "
                f"{len(chunks)} provisions, {embedded} embedded"
            )
