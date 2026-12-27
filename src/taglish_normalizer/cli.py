"""Command line: taglish "d2 na me" """

import argparse
import sys

from . import explain, tag


def main() -> None:
    parser = argparse.ArgumentParser(prog="taglish", description="Normalize Taglish text.")
    parser.add_argument("text", nargs="*", help="text to normalize (default: read stdin)")
    parser.add_argument("--explain", action="store_true", help="show each change and its rule")
    parser.add_argument("--tag", action="store_true", help="show the language of each word")
    args = parser.parse_args()

    text = " ".join(args.text) if args.text else sys.stdin.read().rstrip("\n")
    result, changes = explain(text)
    print(result)
    if args.explain:
        for change in changes:
            print(f"  {change.original} -> {change.normalized}  [{change.rule}]")
    if args.tag:
        print("  " + " ".join(f"{word}/{label}" for word, label in tag(result)))


if __name__ == "__main__":
    main()
