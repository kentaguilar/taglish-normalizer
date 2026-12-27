# taglish-normalizer

Turns Tagalog-English text-speak into readable text. It's a small Python library with no dependencies.

```
d2 na me, san u?   ->   dito na ako, saan ka?
```

Chatbots, search and sentiment models work better on consistent spelling. Filipino users often type `kc`, `2log` and `sobraaaa` instead of `kasi`, `tulog` and `sobra`.

## Install

From a copy of this repository (Python 3.10+):

```
pip install .
```

## Use

```python
from taglish_normalizer import explain, normalize, tag

normalize("kc nmn ang traffic")   # 'kasi naman ang traffic'
explain("araw2")                  # ('araw-araw', [Change('araw2', 'araw-araw', 'reduplication')])
tag("nag-download ako")           # [('nag-download', 'mixed'), ('ako', 'tl')]
```

```
taglish "d2 na me, san u?" --explain --tag
```

## How it works

The first matching rule wins:

| Rule | Example |
|---|---|
| Context | `na me` -> `na ako`, but `tell me` stays |
| Lexicon | `kc` -> `kasi` |
| Elongation | `sobraaaa` -> `sobra` |
| Reduplication | `araw2` -> `araw-araw` |
| Digit | `ma2log` -> `matulog` |
| Missing vowels | `gling` -> `galing`, only if exactly one known word fits |

Links, emails, mentions and hashtags are never changed.

## Results

| Method | Word error rate | Sentences fully correct | Clean sentences changed |
|---|---|---|---|
| No change | 51.7% | 0/30 | 0/15 |
| Lexicon only | 26.2% | 11/30 | 1/15 |
| **All rules** | **18.1%** | **15/30** | **0/15** |

Lower is better for word error rate. Reproduce with `python eval/evaluate.py`; add `--errors` to see every miss.

**Read these numbers with care.** The test set is small and synthetic, was drafted by the same process as the rules, and has not been reviewed by a second Tagalog speaker. Expect lower accuracy on real messages. The first run also exposed a bug (`SSS` became `SA`), which was fixed before this table was made. Words missed by the lexicon were left as misses.

## Limitations

- Small word lists: unlisted shortcuts such as `gus2` and `ngaun` are left as they are.
- Joined words such as `nko` (`na ako`) are not split.
- Single letters such as `b` (`ba`) and `n` (`na`) are not expanded.
- Language tagging has not been evaluated.

## Roadmap

- [ ] Larger, human-reviewed test set
- [ ] Learned model compared against these rules
- [ ] Web demo and PyPI release

## Related work

- [TagLID](https://github.com/andrianllmm/taglid): word-level language identification for Taglish
- [TweetTaglish](https://aclanthology.org/2022.lrec-1.225): a Tagalog-English code-switching dataset

## Contributing

New words and test sentences are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

MIT
