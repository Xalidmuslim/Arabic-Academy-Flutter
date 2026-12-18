import json
import unittest
from pathlib import Path
from unicodedata import normalize


class BaynaPrintedWadhaTest(unittest.TestCase):
    def test_two_headwords_and_ablution_provenance(self):
        root = Path(__file__).resolve().parents[1]
        files = json.loads((root / "assets/data/corpus_manifest.json").read_text())["files"]
        rows = {}
        for filename in files:
            raw = json.loads((root / filename).read_text())
            for row in raw if isinstance(raw, list) else raw["entries"]:
                rows[row["id"]] = row
        for index, arabic in ((1963, "وَضَحَ"), (1964, "وَضْعٌ")):
            card = rows[f"bayna_print380_right_tail_20261218_{index}"]
            self.assertEqual(card["arabic"], normalize("NFC", arabic))
            self.assertEqual(card["source_provenance"]["pdf_page"], 383)
        self.assertIn("editorial_verbs_learning_20261025_018", rows)
        card = rows["bayna_textbook_v2u10_057"]
        self.assertTrue(any(r.get("source_type") == "print_textbook_index_position"
                            for r in card["book_references"]))
        self.assertIn(normalize("NFC", "قَرَأَ الطَّالِبُ بَابَ الْوُضُوءِ."), card["examples_ar"])
        self.assertEqual(card["source_provenance"]["hadith_reference"], "Muslim 251a")
        self.assertEqual(card["example_evidence"][-1], "printed_hadith_excerpt_primary_compared")
