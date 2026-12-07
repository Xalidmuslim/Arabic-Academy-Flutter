"""The first five printed p.55 entries, unique headwords and exact source."""
import json
import re
import unicodedata as u
import unittest
from pathlib import Path


class Print55OpenTest(unittest.TestCase):
    def test_manifest_and_verified_headwords(self):
        base = Path(__file__).resolve().parents[1]
        manifest = json.loads((base / "assets/data/corpus_manifest.json").read_text())
        filename = "assets/data/entries_bayna_print55_20261207.json"
        self.assertEqual(manifest["files"].count(filename), 1)
        rows = json.loads((base / filename).read_text())["entries"][:5]
        expected = ["اِكْتَمَلَ", "اِكْتَنَزَ", "اِكْتَهَلَ", "اِكْتَوَى", "اِكْفَهَرَّ"]
        self.assertEqual([r["arabic"] for r in rows], expected)
        bare = lambda s: "".join(c for c in u.normalize("NFC", s) if not u.combining(c))
        words = {bare(w) for w in expected}
        matches = []
        for path in manifest["files"]:
            for e in json.loads((base / path).read_text())["entries"]:
                if bare(e["arabic"]) in words:
                    matches.append(e["id"])
        self.assertCountEqual(matches, [r["id"] for r in rows])
        for i, (r, n) in enumerate(zip(rows, [2, 2, 1, 1, 2]), 1):
            self.assertEqual(r["id"], f"bayna_print55_20261207_{i:03}")
            self.assertEqual(r["source_provenance"]["pdf_page"], 59)
            self.assertEqual(r["source_provenance"]["printed_page"], 55)
            self.assertEqual(r["example_evidence"].count("printed_source_example"), n)
            self.assertEqual(len(r["examples_ar"]), len(r["example_evidence"]))
            self.assertIsNone(re.search("[А-Яа-яЁё]", r["usage_note_ar"]))
        self.assertIn("الْخَمْسِينَ", rows[2]["examples_ar"][0])
        self.assertEqual(rows[2]["antonyms"], [])
        self.assertEqual(rows[3]["antonyms"], [])
