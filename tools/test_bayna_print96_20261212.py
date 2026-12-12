import json
from pathlib import Path
import unittest

from tools.test_bayna_print88_20261212 import N, get

class Printed96Test(unittest.TestCase):
    def test_right_1_to_4_keep_hamza_and_the_distinct_roots(self):
        f = "entries_bayna_print96_20261212.json"
        revenge, angry, return_, rise = [get(f, f"bayna_print96_20261212_{i:03d}") for i in range(1,4)] + [
            get("entries_advanced_ecology_20261025_b.json", "editorial_earth_20261025_b_016")
        ]
        for r in (revenge, angry, return_, rise):
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (96, 100))
            self.assertEqual(len(r["examples_ar"]), len(r["example_evidence"]))
        self.assertIn(N("يَثْأَرُ"), revenge["grammar"][0])
        self.assertIn(N("يَثُوبُ"), return_["grammar"][0])
        self.assertIn(N("يَثُورُ"), rise["grammar"][0])
        self.assertIn(N("أَثْآرٌ"), angry["grammar"][0])
        self.assertIn(N("ثُوَّارٌ"), angry["grammar"][0])
        self.assertEqual(rise["book_references"][0]["printed_glossary_position"], 15)
        self.assertIn("assets/data/" + f, json.loads(Path("assets/data/corpus_manifest.json").read_text())["files"])
