import json
from pathlib import Path
import unittest
import unicodedata

BASE = Path(__file__).resolve().parents[1]


class Print49Opening(unittest.TestCase):
    def test_printed_headwords_and_existing_id(self):
        asset = "assets/data/entries_bayna_print49_20261207.json"
        self.assertIn(asset, json.loads((BASE / "assets/data/corpus_manifest.json").read_text())["files"])
        entries = json.loads((BASE / asset).read_text())["entries"]
        self.assertEqual(len(entries), 13)
        for item in entries:
            p = item["source_provenance"]
            self.assertEqual((p["printed_page"], p["pdf_page"]), (49, 53))
            self.assertTrue(unicodedata.is_normalized("NFC", item["arabic"]))
        self.assertEqual(sum("sura" in s for s in entries[1]["sources"]), 2)
        stable = json.loads((BASE / "assets/data/entries_level3_07_08.json").read_text())["entries"]
        noun = next(e for e in stable if e["id"] == "l3u08_011")
        self.assertEqual(noun["book_reference"]["index"], 11)
        self.assertEqual(noun["source_provenance"]["printed_page"], 49)
        self.assertEqual(noun["source_provenance"]["cross_reference"], "اسْتَهْزَأَ")
        self.assertTrue(entries[4]["examples_ar"][1].endswith("حَيْرَانَ."))
        self.assertIn("construction_pending", entries[6]["visual_verification"]["status"])
        legacy = json.loads((BASE / "assets/data/entries.json").read_text())["entries"]
        verb = next(e for e in legacy if e["id"] == "l2u05_037")
        self.assertEqual(verb["example_evidence"].count("printed_source_example"), 2)
        self.assertEqual(verb["source_provenance"]["printed_page"], 49)
