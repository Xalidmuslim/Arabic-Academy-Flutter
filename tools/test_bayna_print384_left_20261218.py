import json
import unittest
from pathlib import Path
from unicodedata import normalize


class Printed384LeftTest(unittest.TestCase):
    def test_four_headwords_and_distinct_left_senses(self):
        root = Path(__file__).resolve().parents[1]
        assets = root / "assets/data"
        data = json.loads((assets / "entries_bayna_print384_left_20261218.json").read_text())
        self.assertEqual([r["arabic"] for r in data["entries"]], ["يُسْرٌ", "يَسِيرٌ", "يَقِظٌ"])
        for row in data["entries"]:
            self.assertEqual(row["source_provenance"]["printed_page"], 384)
            self.assertEqual(len(row["examples_ar"]), len(row["example_evidence"]))
        t = json.loads((assets / "entries_bayna_textbook_v3u02_20261210.json").read_text())
        row = next(r for r in t["entries"] if r["id"] == "bayna_textbook_v3u02_038")
        self.assertEqual(row["source_provenance"]["quran_reference"], "87:8")
        self.assertIn(normalize("NFC", "وَنُيَسِّرُكَ لِلْيُسْرَى."), row["examples_ar"])
