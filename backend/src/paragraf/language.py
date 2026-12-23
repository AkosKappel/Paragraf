"""Tells English from Slovak, for questions and answers alike. The two languages share
few short words, so counting function words is enough; a tie goes by Slovak letters."""

import re

NAMES = {"en": "English", "sk": "Slovak"}

ENGLISH = frozenset(
    {"the", "is", "are", "of", "to", "and", "in", "for", "can", "be", "must", "you", "your"}
    | {"if", "or", "not", "with", "by", "has", "have", "what", "how", "when", "where", "who"}
    | {"which", "does", "did", "i", "my", "me", "many", "much", "will", "get", "an"}
)
SLOVAK = frozenset(
    {"je", "sú", "sa", "na", "do", "alebo", "pre", "môže", "musí", "nie", "ako", "zo", "za"}
    | {"ak", "od", "pri", "podľa", "aj", "ktorý", "čo", "kedy", "koľko", "mám", "som", "mi"}
    # Typed without accents, as many do on a phone.
    | {"su", "moze", "mozem", "musi", "podla", "ktory", "co", "kolko", "mam", "ked", "aka", "aky"}
    | {"ake", "kde", "kto", "ma", "mna", "byt", "bez", "pocas", "dostat", "dlho", "keď", "môžem"}
)
SLOVAK_LETTERS = re.compile(r"[áäčďéíľĺňóôŕšťúýž]")


def detect(text: str) -> str:
    """'en' or 'sk'."""
    words = re.findall(r"\w+", text.lower())
    english = sum(w in ENGLISH for w in words)
    slovak = sum(w in SLOVAK for w in words)
    if english != slovak:
        return "en" if english > slovak else "sk"
    return "sk" if SLOVAK_LETTERS.search(text.lower()) else "en"
