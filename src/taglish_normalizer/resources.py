"""Load the word lists shipped with the package."""

from functools import lru_cache
from importlib.resources import files


def _lines(name: str) -> list[str]:
    text = files(__package__).joinpath("data", name).read_text(encoding="utf-8")
    return [s for line in text.splitlines() if (s := line.strip()) and not s.startswith("#")]


@lru_cache(maxsize=None)
def lexicon() -> dict[str, str]:
    """Map each informal spelling to its standard form."""
    return dict(line.split("\t") for line in _lines("lexicon.tsv"))


@lru_cache(maxsize=None)
def vocabulary(language: str) -> frozenset[str]:
    """Return the known words for "tl" or "en"."""
    return frozenset(w for line in _lines(f"{language}.txt") for w in line.split())
