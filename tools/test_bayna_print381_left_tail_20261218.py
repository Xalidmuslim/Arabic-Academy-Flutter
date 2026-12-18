import json
import unittest
from pathlib import Path
from unicodedata import normalize


class Printed381LeftTailTest(unittest.TestCase):
    def test_four_items_right_forms_and_links(self):
        root = Path(__file__).resolve().parents[1]
        files = json.loads((root / "assets/data/corpus_manifest.json").read_text())["files"]
        rows = {}
        for name in files:
            raw = json.loads((root / name).read_text())
            rows.update((r["id"], r) for r in (raw if isinstance(raw, list) else raw["entries"]))
        ids = ("bayna_print381_left_tail_20261218_1982", "l1u11_004",
               "bayna_textbook_v2u04_057", "l1u14_017")
        for ident in ids:
            row = rows[ident]
            self.assertEqual(row["source_provenance"]["printed_page"], 381)
            self.assertEqual(row["source_provenance"]["pdf_page"], 384)
            self.assertEqual(row["examples_ar"], [normalize("NFC", v) for v in row["examples_ar"]])
            self.assertEqual(len(row["examples_ar"]), len(row["example_evidence"]))
        self.assertIn("يَقِبُ", rows[ids[0]]["grammar"][0])
        self.assertEqual(rows[ids[3]]["example_evidence"].count("printed_source_example"), 5)
        for ident, page in zip(ids[1:3], (168, 85)):
            self.assertIn(page, [r.get("printed_lesson_page") for r in rows[ident]["book_references"]])
