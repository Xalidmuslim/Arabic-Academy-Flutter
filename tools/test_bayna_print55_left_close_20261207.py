"""The bottom of printed p. 55: two verbs and a source cross-reference."""
import json
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "assets" / "data"

def entries(file):
    return json.loads((DATA / file).read_text())["entries"]


class Print55LeftCloseTest(unittest.TestCase):
    def test_two_verbs_and_existing_source_links(self):
        req, fire = entries("entries_bayna_print55_20261207.json")[11:13]
        self.assertEqual((req["arabic"], fire["arabic"]), ("اِلْتَمَسَ", "اِلْتَهَبَ"))
        self.assertIn("https://sunnah.com/bukhari:5135", req["sources"])
        self.assertEqual(len(fire["example_evidence"]), 3)
        for file, key in (
            ("entries.json", "l1u15_019"),
            ("entries_level4_draft_05_06.json", "l4draft05_004"),
            ("entries_nouns_health_20261025.json", "ind_noun_health_20261025_101"),
        ):
            x = next(x for x in entries(file) if x["id"] == key)
            self.assertEqual(x["source_provenance"]["cross_reference"], "الْتَهَبَ")
            self.assertEqual(x["source_provenance"]["printed_page"], 55)
            self.assertEqual(x["example_evidence"], ["editorial_example_i3rab_reviewed"])
