"""Measure accuracy. Run: python eval/evaluate.py [--errors]"""

import sys
from pathlib import Path

from taglish_normalizer import normalize
from taglish_normalizer.core import TOKEN
from taglish_normalizer.resources import lexicon

HERE = Path(__file__).parent


def read(name: str) -> list[str]:
    lines = (HERE / name).read_text(encoding="utf-8").splitlines()
    return [line for line in lines if line and not line.startswith("#")]


def edit_distance(a: list[str], b: list[str]) -> int:
    row = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        diagonal, row[0] = row[0], i
        for j, y in enumerate(b, 1):
            diagonal, row[j] = row[j], min(row[j] + 1, row[j - 1] + 1, diagonal + (x != y))
    return row[-1]


def lexicon_only(text: str) -> str:
    return TOKEN.sub(lambda m: lexicon().get(m.group().lower(), m.group()), text)


def main() -> None:
    pairs = [line.split("\t") for line in read("test.tsv")]
    clean = read("clean.txt")
    words = sum(len(expected.split()) for _, expected in pairs)
    print(f"{len(pairs)} informal sentences, {len(clean)} clean sentences\n")
    print("| Method | Word error rate | Sentences fully correct | Clean sentences changed |")
    print("|---|---|---|---|")
    methods = {"No change": str, "Lexicon only": lexicon_only, "All rules": normalize}
    for name, method in methods.items():
        errors = sum(edit_distance(method(x).split(), y.split()) for x, y in pairs)
        exact = sum(method(x) == y for x, y in pairs)
        changed = sum(method(x) != x for x in clean)
        print(f"| {name} | {errors / words:.1%} | {exact}/{len(pairs)} | {changed}/{len(clean)} |")

    if "--errors" in sys.argv:
        for x, y in pairs + [[c, c] for c in clean]:
            if (got := normalize(x)) != y:
                print(f"\ninput:    {x}\nexpected: {y}\ngot:      {got}")


if __name__ == "__main__":
    main()
