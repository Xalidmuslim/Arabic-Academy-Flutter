import json
import unittest
from pathlib import Path
from unicodedata import normalize


class Printed382RightRemainderTest(unittest.TestCase):
    def test_confirmed_entries_and_variants(self):
        assets = Path(__file__).resolve().parents[1] / "assets/data"
        name = "entries_bayna_print382_right_middle_20261218.json"
        data = json.loads((assets / name).read_text())
        self.assertIn("assets/data/" + name, json.loads((assets / "corpus_manifest.json").read_text())["files"])
        values = [normalize("NFC", v) for v in
                  ("وَقِيعَةٌ", "وِكَاءٌ", "وَكْرٌ", "وَكَزَ", "وَكَلَ", "وُكَلَاءُ", "وَكْنٌ")]
        self.assertEqual([r["arabic"] for r in data["entries"]], values)
        for r in data["entries"]:
            self.assertEqual(r["source_provenance"]["pdf_page"], 386)
            self.assertEqual(len(r["examples_ar"]), len(r["example_evidence"]))
        rows = dict(zip(values, data["entries"]))
        self.assertTrue(rows[values[1]]["examples_ar"][0].startswith(normalize("NFC", "حُلَّ")))
        self.assertIn("تَكِلْنَا", rows[values[4]]["examples_ar"][0])
        self.assertEqual(rows[values[5]]["source_provenance"]["cross_reference_to"], "وَكِيلٌ")
