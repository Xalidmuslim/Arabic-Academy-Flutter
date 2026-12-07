"""Maintain checked headwords and their print/PDF boundaries."""
import json
import unittest
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PATH = "assets/data/entries_bayna_print53_20261207.json"
N = lambda s: unicodedata.normalize("NFC", s)


class BaynaPrint53OpenTest(unittest.TestCase):
    def test_checked_headwords_and_attribution(self):
        manifest = json.loads((ROOT / "assets/data/corpus_manifest.json").read_text())
        self.assertIn(PATH, manifest["files"])
        rows = json.loads((ROOT / PATH).read_text())["entries"]
        words = list(map(N, ["اِفْتَرَسَ", "اِفْتَرَقَ", "اِفْتِقَارٌ", "اِفْتَقَدَ", "اِفْتَقَرَ"]))
        self.assertEqual([r["arabic"] for r in rows[:5]], words)
        for i, r in enumerate(rows[:5], 1):
            self.assertEqual(r["id"], f"bayna_print53_20261207_{i:03}")
            self.assertEqual(r["source_provenance"]["printed_page"], 53)
            self.assertEqual(r["source_provenance"]["pdf_page"], 57)
            self.assertEqual(len(r["examples_ar"]), len(r["example_evidence"]))
            self.assertTrue(r["sources"])
            self.assertFalse(any("А" <= c <= "я" for c in r["meaning_ar"]))
        self.assertEqual(rows[2]["source_provenance"]["cross_reference"], "افْتَقَرَ")
        self.assertEqual(rows[2]["example_evidence"], ["editorial_example_i3rab_reviewed"])
        self.assertIn(N("فِي اللَّيْلَةِ الظَّلْمَاءِ يُفْتَقَدُ الْبَدْرُ."), rows[3]["examples_ar"])
