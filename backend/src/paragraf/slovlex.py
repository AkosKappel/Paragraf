"""Parse consolidated law texts from Slov-Lex into provisions (one per §)."""

import re
from dataclasses import dataclass
from datetime import date

from bs4 import BeautifulSoup, Tag

BASE_URL = "https://static.slov-lex.sk/static/SK/ZZ"

_PARAGRAF_ID = re.compile(r"paragraf-\d+[a-z]*")
_VERSION_FILE = re.compile(r"\b(\d{8})\.html")
_SPACE_BEFORE_PUNCT = re.compile(r"\s+([,.;:)])")


@dataclass(frozen=True)
class Provision:
    anchor: str  # Slov-Lex element id, e.g. "paragraf-5"
    label: str  # "§ 5"
    heading: str  # "" when the § has no heading of its own
    text: str


def version_url(law: str, version: str) -> str:
    """URL of one version of a law, e.g. ("185/2015", "2026-09-01")."""
    number, year = law.split("/")
    return f"{BASE_URL}/{year}/{number}/{version.replace('-', '')}.html"


def index_url(law: str) -> str:
    """URL of the page that lists every version of a law."""
    number, year = law.split("/")
    return f"{BASE_URL}/{year}/{number}/"


def version_in_force(index_html: str, today: date) -> date:
    """The newest version that has taken effect; the index also lists future ones."""
    versions = {date.fromisoformat(v) for v in _VERSION_FILE.findall(index_html)}
    return max(v for v in versions if v <= today)


def parse_provisions(html: str) -> list[Provision]:
    soup = BeautifulSoup(html, "html.parser")
    # Footnote markers would leave stray digits ("norma, 2 )") in the text.
    for link in soup.select('a[href^="#poznamky"]'):
        link.decompose()

    provisions = []
    for div in soup.find_all("div", id=_PARAGRAF_ID):
        # A law that amends another quotes the amended § inside a "citat" block.
        if not _PARAGRAF_ID.fullmatch(div["id"]) or div.find_parent(class_="citat"):
            continue
        label = _child_text(div, "paragrafOznacenie")
        heading = _child_text(div, "paragrafNadpis")
        body = [
            _clean(child.get_text(" "))
            for child in div.find_all(recursive=False)
            if not _has_class(child, "paragrafOznacenie", "paragrafNadpis")
        ]
        provisions.append(Provision(div["id"], label, heading, " ".join(filter(None, body))))
    return provisions


def _child_text(div: Tag, css_class: str) -> str:
    child = div.find(class_=css_class, recursive=False)
    return _clean(child.get_text(" ")) if child else ""


def _has_class(tag: Tag, *classes: str) -> bool:
    return any(c in tag.get("class", []) for c in classes)


def _clean(text: str) -> str:
    return _SPACE_BEFORE_PUNCT.sub(r"\1", " ".join(text.split()))
