# Contributing

You don't need machine learning experience. The easiest way to help is to add words.

- **Shortcuts:** add `informal<TAB>standard` to `src/taglish_normalizer/data/lexicon.tsv`. Skip a spelling if it has several common meanings.
- **Vocabulary:** add standard words to `tl.txt` or `en.txt` in the same folder.
- **Test sentences:** add them to `eval/test.tsv`. Write them yourself, and never paste private messages.

Don't add words to the lexicon just because the evaluation missed them. That raises the score without making the tool better on new text.

Before opening a pull request:

```
pip install -e .
python -m unittest discover tests
python eval/evaluate.py --errors
```
