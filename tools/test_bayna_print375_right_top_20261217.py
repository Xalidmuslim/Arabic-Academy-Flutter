import json
import unittest
from pathlib import Path

D = Path(__file__).resolve().parents[1] / "assets/data"
F = "entries_bayna_print375_right_top_20261217.json"


class Print375RightTopTest(unittest.TestCase):
    def test_recovered_headwords_and_explicit_quran_quote_gap(self):
        m = json.loads((D / "corpus_manifest.json").read_bytes())
        self.assertEqual(m["files"].count("assets/data/" + F), 1)
        rows = json.loads((D / F).read_bytes())["entries"]
        self.assertEqual([r["arabic"] for r in rows], ["وَبَرٌ", "وَبِيلٌ", "وَتَدٌ"])
        for r, q in zip(rows, ("16:80", "73:16", "78:7")):
            p = r["source_provenance"]
            self.assertEqual((p["printed_page"], p["pdf_page"], p["quran_reference"]), (375, 378, q))
            self.assertEqual(r["example_evidence"].count("printed_quran_excerpt"), 1)
        self.assertIn("…", rows[0]["examples_ar"][-1])
        self.assertTrue(rows[0]["source_provenance"]["display_marks_ellipsis"])
