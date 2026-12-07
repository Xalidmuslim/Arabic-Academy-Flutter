"""Check the first four headings' original example boundaries and legacy identifiers."""
import json
import unittest
import unicodedata
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "assets/data"
N = lambda s: unicodedata.normalize("NFC", s)


def entries(stem):
    return json.loads((DATA / f"entries_{stem}.json").read_text())["entries"]


class BaynaPrint53LeftStartTest(unittest.TestCase):
    def test_verified_quotes_and_inherited_examples(self):
        a, b = entries("bayna_print53_20261207")[7:9]
        self.assertEqual([a["arabic"], b["arabic"]], ["اِقْتَحَمَ", "اِقْتَدَى"])
        self.assertEqual(a["examples_ar"][0], "﴿فَلَا اقْتَحَمَ الْعَقَبَةَ﴾")
        self.assertEqual(a["example_evidence"].count("printed_source_example"), 1)
        self.assertEqual(b["examples_ar"][1], "﴿فَبِهُدَاهُمُ اقْتَدِهْ﴾")
        x = next(e for e in entries("advanced_astronomy_20261025") if e["id"] == "editorial_astronomy_20261025_061")
        self.assertIn(N("اقْتَرَبَ الْمُذَنَّبُ مِنَ الشَّمْسِ."), x["examples_ar"])
        self.assertIn(N("﴿اقْتَرَبَ لِلنَّاسِ حِسَابُهُمْ﴾"), x["examples_ar"])
        self.assertIn(N("﴿وَاقْتَرَبَ الْوَعْدُ الْحَقُّ﴾"), x["examples_ar"])
        y = next(e for e in entries("verbs_learning_20261025") if e["id"] == "editorial_verbs_learning_20261025_031")
        self.assertIn(N("اِقْتَرَحَ الطَّالِبُ طَرِيقَةً أَسْهَلَ."), y["examples_ar"])
        for e in (a, b, x, y):
            self.assertEqual(e["source_provenance"]["pdf_page"], 57)
            self.assertEqual(e["source_provenance"]["printed_page"], 53)
