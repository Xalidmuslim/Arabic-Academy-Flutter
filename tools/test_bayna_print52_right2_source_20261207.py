import json
import unittest
from pathlib import Path


class Print52RightEnd(unittest.TestCase):
    def test_headwords_and_example_attribution(self):
        file = Path(__file__).resolve().parents[1]/"assets/data/entries_bayna_print52_20261207.json"
        rows = {e["id"]:e for e in json.loads(file.read_text())["entries"]}
        for idx, n in [(4,2),(5,0),(6,1),(7,0)]:
            e=rows[f"bayna_print52_20261207_{idx:03}"]
            self.assertEqual(e["source_provenance"]["printed_page"],52)
            self.assertEqual(e["example_evidence"].count("printed_source_example"),n)
        self.assertIn("printed_example_omitted_ar",rows["bayna_print52_20261207_005"]["source_provenance"])
        self.assertTrue(rows["bayna_print52_20261207_007"]["source_provenance"]["cross_reference"])
