import json
from pathlib import Path
import unittest
from unicodedata import normalize

D = Path(__file__).resolve().parents[1] / "assets/data"

def N(text):
    return normalize("NFC", text)

def get(file, ident):
    return next(row for row in json.loads((D / file).read_text())["entries"] if row["id"] == ident)

class Printed87Test(unittest.TestCase):
    def test_right_opening_preserves_the_explicit_references_and_old_daily_id(self):
        offer = get("entries_daily_food_20261025.json", "editorial_daily_food_20261025_060")
        approach = get("entries_bayna_print87_20261212.json", "bayna_print87_20261212_002")
        decided = get("entries_bayna_print87_20261212.json", "bayna_print87_20261212_003")
        near = get("entries_bayna_print87_20261212.json", "bayna_print87_20261212_004")
        report = get("entries.json", "l1u15_009")
        for r in [offer, approach, decided, near, report]:
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (87, 91))
        self.assertEqual(offer["source_provenance"]["cross_reference"], N("قَدَّمَ"))
        self.assertEqual(near["source_provenance"]["cross_reference"], N("قَرَّبَ"))
        self.assertEqual(decided["example_evidence"], ["printed_source_example"] * 2)
        self.assertEqual(report["examples_ar"][0], N("كَتَبَ الطَّبِيبُ التَّقْرِيرَ الطِّبِّيَّ لِلْمَرِيضِ، وَكَتَبَ الْمُدِيرُ التَّقْرِيرَ النِّهَائِيَّ لِلشَّرِكَةِ."))
        self.assertIn(N("قَرَأَ الطَّبِيبُ التَّقْرِيرَ."), report["examples_ar"])
        self.assertTrue(report["book_references"])

    def test_runtime_corpus_includes_page_87(self):
        manifest = json.loads((D / "corpus_manifest.json").read_text())
        self.assertIn("assets/data/entries_bayna_print87_20261212.json", manifest["files"])
