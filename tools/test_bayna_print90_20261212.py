from tools.test_bayna_print88_20261212 import get,N
from pathlib import Path
import json
import unittest

class Printed90Test(unittest.TestCase):
    def test_right_opening_tracks_printed_and_editorial_evidence_separately(self):
        f = "entries_bayna_print90_20261212.json"
        persist, doubt, exercises, cohere = [get(f, f"bayna_print90_20261212_{i:03d}") for i in [1, 2, 3, 4]]
        for r in [persist, doubt, exercises, cohere]:
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (90, 94))
        self.assertEqual(persist["example_evidence"], ["editorial_example_i3rab_reviewed"])
        self.assertEqual(doubt["source_provenance"]["quran_reference"], "53:55")
        self.assertEqual(doubt["examples_ar"][2], N("فَبِأَيِّ آلَاءِ رَبِّكَ تَتَمَارَى"))
        self.assertEqual(exercises["source_provenance"]["cross_reference"], N("تَمْرِينٌ"))
        self.assertEqual(cohere["example_evidence"], ["printed_source_example"] * 2)
        manifest = json.loads(Path("assets/data/corpus_manifest.json").read_text())
        self.assertIn("assets/data/" + f, manifest["files"])
