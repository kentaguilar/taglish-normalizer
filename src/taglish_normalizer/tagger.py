"""Label words as Tagalog (tl), English (en), mixed or unknown (unk)."""

import re

from .core import TOKEN
from .resources import vocabulary

# A Tagalog prefix, optionally a repeated syllable and a hyphen: nag-, nagda-
PREFIX = re.compile(
    r"(?:nakaka|nakapag|makapag|naka|maka|nag|mag|pag|pina|ipa|na|ma|ka|i)(?:[a-z]{1,3})?-?"
)


def tag_word(word: str) -> str:
    word = word.lower()
    if word in vocabulary("tl"):
        return "tl"
    if word in vocabulary("en"):
        return "en"
    if "-" in word and all(part in vocabulary("tl") for part in word.split("-")):
        return "tl"
    # Bases need 3+ letters so short English words do not match by accident.
    for i in range(1, len(word) - 2):
        if word[i:] in vocabulary("en") and PREFIX.fullmatch(word[:i]):
            return "mixed"
    return "unk"


def tag(text: str) -> list[tuple[str, str]]:
    """Label each word. Numbers, links, mentions and hashtags are skipped."""
    return [
        (m.group(), tag_word(m.group()))
        for m in TOKEN.finditer(text)
        if m.group("word") and not m.group().isdigit()
    ]
