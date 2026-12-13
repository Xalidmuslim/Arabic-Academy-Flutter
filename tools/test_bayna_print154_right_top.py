import json
from pathlib import Path
import unittest
from unicodedata import normalize

ROOT = Path("assets/data")

def entry(filename, word_id):
    return next(e for e in json.loads((ROOT / filename).read_text())["entries"] if e["id"] == word_id)

class BaynaPrint154RightTopTest(unittest.TestCase):
    def test_marble_retains_identity_and_printed_example(self):
        x = entry("entries_editorial_architecture_20261026.json", "editorial_architecture_20261026_120")
        self.assertEqual(x["source_provenance"]["printed_page"], 154)
        self.assertEqual(x["examples_ar"][0], "هَذَا بَيْتٌ مِنْ رُخَامٍ، وَسِعْرُهُ غَالٍ.")
        self.assertEqual(x["antonyms"], [])

    def test_permission_and_license_remain_distinct_senses(self):
        f = "entries_bayna_print154_right_top_20261213.json"
        plural = entry(f, "bayna_print154_20261213_002")
        one = entry(f, "bayna_print154_20261213_003")
        self.assertEqual(plural["arabic"], "رُخَصٌ")
        self.assertEqual(plural["source_provenance"]["cross_reference"], "رُخْصَةٌ")
        self.assertEqual(one["arabic"], "رُخْصَةٌ")
        self.assertEqual(one["source_provenance"]["printed_plural"], "رُخَصٌ")
        self.assertIn(normalize("NFC", "وَثِيقَةٌ"), one["additional_meanings_ar"][0])
        self.assertEqual(one["example_evidence"], ["printed_source_example"] * 2)
        self.assertNotIn("quran_reference", one["source_provenance"])
