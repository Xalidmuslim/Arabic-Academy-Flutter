import json
import unittest
import unicodedata
from pathlib import Path

D = Path(__file__).resolve().parents[1] / "assets/data"

class Print51Mid(unittest.TestCase):
    def test_scan_identity_and_examples(self):
        entries = []
        for name in ("entries_bayna_print51_20261207.json", "entries.json", "entries_level2_13_14.json"):
            entries.extend(json.loads((D / name).read_text())["entries"])
        expected = {
            "bayna_print51_20261207_004": ("اِعْتَادَ", 2),
            "bayna_print51_20261207_005": ("اِعْتَبَرَ", 2),
            "bayna_print51_20261207_006": ("اِعْتِدَاءٌ", 0),
            "l1u10_031": ("اِعْتَدَلَ", 3),
            "l2u14_040": ("اِعْتَدَى", 1),
        }
        for entry_id, (head, example_count) in expected.items():
            matches = [e for e in entries if e["id"] == entry_id]
            self.assertEqual(len(matches), 1, entry_id)
            e = matches[0]
            self.assertEqual(e["arabic"], unicodedata.normalize("NFC", head))
            self.assertEqual(e["source_provenance"]["printed_page"], 51)
            self.assertEqual(e["source_provenance"]["pdf_page"], 55)
            self.assertEqual(e["example_evidence"].count("printed_source_example"), example_count)
            self.assertTrue(e["grammar"] and e["sources"] and e["synonyms"] and e["antonyms"])
        e = next(e for e in entries if e["id"] == "l2u14_040")
        self.assertTrue(e["source_provenance"]["printed_quote_continues_in_left_column"])
        self.assertEqual(e["book_reference"]["chapter"], 14)
