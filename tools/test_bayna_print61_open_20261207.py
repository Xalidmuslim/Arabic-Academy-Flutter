import json
import unittest
from pathlib import Path

P = Path(__file__).resolve().parents[1] / "assets/data"


class PrintedPage61OpeningTest(unittest.TestCase):
    def test_confirmed_headwords(self):
        manifest = json.loads((P / "corpus_manifest.json").read_text())["files"]
        file = "entries_bayna_print61_20261207.json"
        self.assertIn("assets/data/" + file, manifest)
        first, third = json.loads((P / file).read_text())["entries"][:2]
        old = json.loads((P / "entries_emotional_literacy_20261025.json").read_text())["entries"]
        second = next(x for x in old if x["id"] == "editorial_emotional_20261025_001")
        for r in (first, second, third):
            self.assertEqual(r["source_provenance"]["printed_page"], 61)
            self.assertEqual(r["source_provenance"]["pdf_page"], 65)
        self.assertEqual([first["arabic"], second["arabic"], third["arabic"]],
                         ["اِنْفَصَمَ", "اِنْفِعَالٌ", "اِنْفَعَلَ"])
        self.assertIn("لَا انْفِصَامَ لَهَا", first["examples_ar"][2])
        self.assertEqual(first["example_evidence"], ["printed_source_example"] * 3)
        self.assertEqual(second["example_evidence"], ["printed_source_example"] * 3 +
                         ["editorial_example_i3rab_reviewed"])
        self.assertEqual(third["example_evidence"], ["editorial_example_i3rab_reviewed"])
