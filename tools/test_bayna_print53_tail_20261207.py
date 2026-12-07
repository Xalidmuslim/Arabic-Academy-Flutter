"""Preserve the last headings, prior ID and the split print reference."""
import json
import unittest
import unicodedata
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "assets/data"
N = lambda s: unicodedata.normalize("NFC", s)


class BaynaPrint53TailTest(unittest.TestCase):
    def test_verified_last_five_headings_and_cross_page_examples(self):
        legacy = json.loads((DATA / "entries_verbs_social_20261025.json").read_text())["entries"]
        loan = next(e for e in legacy if e["id"] == "editorial_verbs_social_20261025_076")
        self.assertEqual(loan["source_provenance"]["printed_page"], 53)
        self.assertIn(N("اِقْتَرَضَ الرَّجُلُ مَبْلَغًا لِشِرَاءِ أَدَاةٍ."), loan["examples_ar"])
        rows = json.loads((DATA / "entries_bayna_print53_20261207.json").read_text())["entries"]
        self.assertEqual([x["arabic"] for x in rows[9:]], list(map(N, ["اِقْتَرَعَ","اِقْتَرَنَ","اِقْتَسَمَ","اِقْتَصَّ"])))
        self.assertEqual(rows[-1]["source_provenance"]["continuation_pages"], [{"printed_page":54,"pdf_page":58}])
        self.assertIn(N("يَوْمَ تَقْتَصُّ الشَّاةُ الْجَلْحَاءُ مِنَ الشَّاةِ الْقَرْنَاءِ"), rows[-1]["examples_ar"])
        self.assertIn("https://sunnah.com/muslim:2582", rows[-1]["sources"])
        for e in [loan,*rows[9:]]:
            self.assertEqual(e["visual_verification"]["pdf_page"], 57)
            self.assertEqual(len(e["example_evidence"]), len(e["examples_ar"]))
            self.assertTrue(e["synonyms"])
