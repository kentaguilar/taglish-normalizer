import unittest

from taglish_normalizer import explain, normalize, tag_word
from taglish_normalizer.resources import lexicon


class NormalizeTest(unittest.TestCase):
    def check(self, cases):
        for text, expected in cases.items():
            with self.subTest(text=text):
                self.assertEqual(normalize(text), expected)

    def test_each_rule(self):
        self.check({
            "kc": "kasi",
            "sobraaaa": "sobra",
            "araw2": "araw-araw",
            "ma2log": "matulog",
            "gling": "galing",
        })

    def test_context(self):
        self.check({
            "d2 na me, san u?": "dito na ako, saan ka?",
            "tell me": "tell me",
            "see u": "see you",
        })

    def test_leaves_protected_text_alone(self):
        for text in ["https://x.com/d2", "kc@example.com", "@cya #kc", "San Jose", "100 2", ""]:
            with self.subTest(text=text):
                self.assertEqual(normalize(text), text)

    def test_keeps_case_spacing_and_punctuation(self):
        self.check({"Bkt  wla?!\n": "Bakit  wala?!\n", "BKT": "BAKIT"})

    def test_unlisted_acronym_is_kept(self):
        for text in ["GLNG", "SSS"]:
            with self.subTest(text=text):
                self.assertEqual(normalize(text), text)

    def test_normalizing_twice_changes_nothing_more(self):
        for word in lexicon():
            with self.subTest(word=word):
                once = normalize(word)
                self.assertEqual(normalize(once), once)

    def test_explain_reports_the_rule(self):
        _, changes = explain("kc")
        self.assertEqual(changes, [("kc", "kasi", "lexicon")])


class TagTest(unittest.TestCase):
    def test_labels(self):
        cases = {
            "bahay": "tl", "araw-araw": "tl", "traffic": "en",
            "nag-download": "mixed", "nagda-drive": "mixed", "zzz": "unk",
        }
        for word, label in cases.items():
            with self.subTest(word=word):
                self.assertEqual(tag_word(word), label)


if __name__ == "__main__":
    unittest.main()
