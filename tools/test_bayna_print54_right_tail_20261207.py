"""Keep the page's last six right-column headwords and example provenance."""
import json
import unicodedata
import unittest
from pathlib import Path


class RightTail54Test(unittest.TestCase):
    def test_word_order_and_source(self):
        f = Path(__file__).resolve().parents[1] / "assets/data/entries_bayna_print54_20261207.json"
        rows = json.loads(f.read_text())["entries"][2:8]
        words = ["اِقْتَفَى", "اِقْتَلَعَ", "اِقْتِنَاءٌ", "اِقْتَنَصَ", "اِقْتَنَعَ", "اِقْتَنَى"]
        self.assertEqual([r["arabic"] for r in rows], words)
        for i, (r, n) in enumerate(zip(rows, [2, 1, 0, 2, 1, 2]), 3):
            self.assertEqual(r["id"], f"bayna_print54_20261207_{i:03}")
            self.assertEqual(r["source_provenance"]["pdf_page"], 58)
            self.assertEqual(r["example_evidence"].count("printed_source_example"), n)
        self.assertEqual(rows[2]["source_provenance"]["cross_reference"], "اقْتَنَى")
        self.assertEqual(rows[2]["example_evidence"], ["editorial_example_i3rab_reviewed"])
        self.assertIn(unicodedata.normalize("NFC", "بَعْضُ النَّاسِ مُولَعُونَ بِاقْتِنَاءِ كُلِّ جَدِيدٍ."),rows[-1]["examples_ar"])
