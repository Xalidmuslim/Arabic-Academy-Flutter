"""Printed references and retained IDs on three right-column page-55 entries."""
import json
import unittest
from pathlib import Path

class Print55RightTail(unittest.TestCase):
    def test_kept_items_and_new_verb(self):
        root = Path(__file__).resolve().parents[1] / "assets/data"
        def load(f): return json.loads((root / f).read_text())["entries"]
        extra = load("entries_bayna_print55_20261207.json")[7:8]
        self.assertEqual([r["arabic"] for r in extra], ["اِلْتَزَمَ"])
        self.assertEqual(extra[0]["example_evidence"], ["printed_source_example"] * 2)
        for file, id, n in [
            ("entries.json", "l2u03_028", 0),
            ("entries_level4_draft_05_06.json", "l4draft06_006", 0),
            ("entries_nouns_commerce_20261025.json", "ind_noun_commerce_20261026_076", 0),
            ("entries_advanced_communication_20261025.json", "editorial_communication_20261025_025", 0),
            ("entries_practical_crafts_20261025.json", "editorial_crafts_20261025_060", 3),
        ]:
            r = next(r for r in load(file) if r["id"] == id)
            self.assertEqual(r["source_provenance"]["printed_page"], 55)
            self.assertEqual(r["source_provenance"]["pdf_page"], 59)
            self.assertEqual(r["example_evidence"].count("printed_source_example"), n)
            self.assertEqual(r["example_evidence"].count("editorial_example_i3rab_reviewed"), 1)
            if n == 0:
                self.assertEqual(r["source_provenance"]["cross_reference"], "الْتَزَمَ")
            else:
                self.assertTrue(r["examples_ar"][0].endswith("بِالْعَظْمِ."))
