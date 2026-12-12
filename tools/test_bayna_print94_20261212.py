import json
from pathlib import Path
import unittest

from tools.test_bayna_print88_20261212 import N, get

class Printed94Test(unittest.TestCase):
    def test_right_opening_preserves_the_printed_boundary_and_textbook_link(self):
        f = "entries_bayna_print94_20261212.json"
        eager, tense = [get(f, f"bayna_print94_20261212_{i:03d}") for i in (1,4)]
        dally = get("entries_bayna_textbook_v3u06_20261210.json", "bayna_textbook_v3u06_020")
        repent = get("entries_level2_11_12.json", "l2u11_020")
        for r in (eager, dally, repent, tense):
            p = r["source_provenance"]
            self.assertEqual((p["printed_page"], p["pdf_page"]), (94, 98))
        self.assertEqual(eager["source_provenance"]["printed_feminine"], N("تَوَّاقَةٌ"))
        self.assertEqual(dally["book_references"][0]["printed_glossary_position"], 20)
        self.assertEqual(repent["source_provenance"]["quran_reference"], "66:8")
        self.assertTrue(repent["examples_ar"][0].endswith(N("تَوْبَةً نَصُوحًا")))
        self.assertEqual(tense["example_evidence"], ["printed_source_example"] * 2)
        self.assertIn("assets/data/" + f, json.loads(Path("assets/data/corpus_manifest.json").read_text())["files"])
