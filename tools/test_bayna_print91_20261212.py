from tools.test_bayna_print88_20261212 import get,N
import json
from pathlib import Path
import unittest

class Printed91Test(unittest.TestCase):
    def test_right_opening_preserves_the_cross_reference_illustrations_and_links(self):
        f = "entries_bayna_print91_20261212.json"
        crocodile, hold, feign = [get(f, f"bayna_print91_20261212_{i:03d}") for i in [2,3,4]]
        rip = get("entries_bayna_textbook_v2u12_20261210.json", "bayna_textbook_v2u12_020")
        walk = get("entries.json", "l2u02_038")
        for r in [rip, crocodile, hold, feign, walk]:
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (91, 95))
        self.assertEqual(rip["source_provenance"]["cross_reference"], N("مَزَّقَ"))
        self.assertEqual(rip["example_evidence"], ["editorial_example_i3rab_reviewed"])
        self.assertTrue(rip["book_references"] and walk["book_references"])
        self.assertEqual(crocodile["source_provenance"]["printed_illustration"], "crocodile_at_water_edge")
        self.assertIn(N("الزَّوَاحِفِ"), crocodile["usage_note_ar"])
        self.assertEqual(hold["example_evidence"], ["printed_source_example"] * 2)
        self.assertEqual(feign["example_evidence"], ["printed_source_example"] * 2)
        self.assertEqual(walk["source_provenance"]["printed_illustration"], "two_people_walking_outdoors")
        self.assertIn("assets/data/" + f, json.loads(Path("assets/data/corpus_manifest.json").read_text())["files"])
