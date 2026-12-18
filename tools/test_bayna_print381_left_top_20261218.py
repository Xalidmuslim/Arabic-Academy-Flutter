import json
import unittest
from pathlib import Path
from unicodedata import normalize


class BaynaPrinted381LeftTopTest(unittest.TestCase):
    def test_plural_cross_references_and_existing_prevention(self):
        root = Path(__file__).resolve().parents[1]
        files = json.loads((root / "assets/data/corpus_manifest.json").read_text())["files"]
        rows = {}
        for name in files:
            raw = json.loads((root / name).read_text())
            rows.update((r["id"], r) for r in (raw if isinstance(raw, list) else raw["entries"]))
        for index, arabic in ((1977, "وَفَى"), (1978, "وَفَيَاتٌ"), (1979, "وَفِيرٌ"),
                              (1980, "وَقَائِعُ"), (1981, "وَقَاحَةٌ")):
            card = rows[f"bayna_print381_left_top_20261218_{index}"]
            self.assertEqual(card["arabic"], normalize("NFC", arabic))
            self.assertEqual(card["source_provenance"]["pdf_page"], 384)
        self.assertEqual(rows["bayna_print381_left_top_20261218_1980"]["source_provenance"]["cross_reference_to"], "وَقِيعَةٌ")
        card = rows["l2u01_021"]
        self.assertTrue(any(ref.get("printed_lesson_page") == 259 for ref in card["book_references"]))
        self.assertEqual(card["example_evidence"][-1], "printed_source_example")
        self.assertIn("l4draft05_006", rows)
