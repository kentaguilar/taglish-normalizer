"""Rule-based normalizer. Rules run in order and the first match wins."""

import re
from functools import lru_cache
from typing import NamedTuple

from .resources import lexicon, vocabulary

# URLs, emails, mentions and hashtags are matched first so they stay untouched.
TOKEN = re.compile(
    r"(?P<keep>https?://\S+|www\.\S+|[\w.+-]+@[\w-]+\.[\w.-]+|[@#]\w+)"
    r"|(?P<word>\w+(?:['’-]\w+)*)"
)
VOWELS = set("aeiou")

# "me" and "u" are English, but text-speak also uses them for "ako" and "ka".
ME_AS_AKO = {"na", "pa", "din", "rin", "lang", "nga", "naman", "dito"}
U_AS_KA = {"saan", "nasaan", "kailan", "bakit", "paano", "kumain", "na", "pa", "hindi"}


class Change(NamedTuple):
    original: str
    normalized: str
    rule: str


def _known(word: str) -> bool:
    return word in vocabulary("tl") or word in vocabulary("en")


def _is_subsequence(short: str, full: str) -> bool:
    letters = iter(full)
    return all(c in letters for c in short)


def _consonants(word: str) -> str:
    return "".join(c for c in word if c not in VOWELS)


@lru_cache(maxsize=4096)
def _restore_vowels(word: str) -> str | None:
    """Expand "wla" to "wala", only if exactly one known word fits."""
    if len(word) < 3 or not word.isalpha() or word[0] in VOWELS or word[1] in VOWELS:
        return None
    skeleton = _consonants(word)
    matches = [
        w for w in vocabulary("tl")
        if len(w) > len(word) and _consonants(w) == skeleton and _is_subsequence(word, w)
    ]
    return matches[0] if len(matches) == 1 else None


def _apply_rules(word: str, previous: str) -> tuple[str, str] | None:
    if word == "me" and previous in ME_AS_AKO:
        return "ako", "context"
    if word == "u" and previous in U_AS_KA:
        return "ka", "context"
    if word in lexicon():
        return lexicon()[word], "lexicon"
    if _known(word):
        return None

    # sobraaaa -> sobra, but leave a single repeated letter such as "SSS"
    if len(set(word)) > 1 and re.search(r"([^\W\d])\1{2,}", word):
        for keep in (r"\1", r"\1\1"):
            short = re.sub(r"([^\W\d])\1{2,}", keep, word)
            if short in lexicon():
                return lexicon()[short], "elongation"
            if _known(short):
                return short, "elongation"

    # araw2 -> araw-araw
    if word.endswith("2") and word[:-1] in vocabulary("tl"):
        return f"{word[:-1]}-{word[:-1]}", "reduplication"

    # ma2log -> matulog
    if "2" in word and (spelled := word.replace("2", "tu")) in vocabulary("tl"):
        return spelled, "digit"

    if restored := _restore_vowels(word):
        return restored, "vowels"
    return None


def _match_case(source: str, target: str) -> str:
    if len(source) > 1 and source.isupper():
        return target.upper()
    return target[0].upper() + target[1:] if source[0].isupper() else target


def explain(text: str) -> tuple[str, list[Change]]:
    """Return the normalized text and the list of changes that were made."""
    changes: list[Change] = []
    previous = ""

    def replace(match: re.Match) -> str:
        nonlocal previous
        token = match.group()
        word = token.lower()
        # "San Jose" is a place, not "saan".
        is_place = token == "San" and re.match(r"\s+[A-Z]", text[match.end():])
        result = None if match.group("keep") or is_place else _apply_rules(word, previous)
        # Unlisted all-caps words are more likely acronyms than text-speak.
        if result and result[1] == "vowels" and token.isupper():
            result = None
        if result is None:
            previous = word
            return token
        previous = result[0].split()[-1]
        output = _match_case(token, result[0])
        changes.append(Change(token, output, result[1]))
        return output

    return TOKEN.sub(replace, text), changes


def normalize(text: str) -> str:
    """Rewrite informal Taglish spellings in their standard form."""
    return explain(text)[0]
