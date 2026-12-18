import json
import unittest
from unicodedata import normalize
from pathlib import Path


class Printed384RightEndTest(unittest.TestCase):
    def test_orphan_and_hand_corpus(self):
        root = Path(__file__).resolve().parents[1]
        assets = root / "assets/data"
        data = json.loads((assets / "entries_bayna_print384_right_tail_20261218.json").read_text())
        rows = {r["arabic"]: r for r in data["entries"]}
        self.assertEqual(set(rows), {"يَتَامَى", "يَتِيمٌ"})
        self.assertEqual(rows["يَتَامَى"]["source_provenance"]["cross_reference_to"], "يَتِيمٌ")
        self.assertEqual(rows["يَتِيمٌ"]["source_provenance"]["quran_reference"], "93:9")
        doc = json.loads((assets / "entries_semantic_disambiguation_20261025.json").read_text())
        hand = next(r for r in (doc if isinstance(doc, list) else doc["entries"])
                    if r["id"] == "semantic_polysemy_20261025_003")
        p = hand["source_provenance"]
        self.assertEqual((p["printed_page"], p["pdf_page"], p["quran_reference"]), (384, 386, "111:1"))
        self.assertIn(normalize("NFC", "تَبَّتْ يَدَا أَبِي لَهَبٍ وَتَبَّ."), hand["examples_ar"])
