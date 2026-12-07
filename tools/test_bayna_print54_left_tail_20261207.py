"""Keep the last three printed heads, source examples, and prior discovery ID."""
import json
import unicodedata
import unittest
from pathlib import Path
DATA = Path(__file__).resolve().parents[1] / "assets/data"
N = lambda s: unicodedata.normalize("NFC", s)


class LeftTail54Test(unittest.TestCase):
    def test_last_three_heads_and_old_example(self):
        rows = json.loads((DATA / "entries_bayna_print54_20261207.json").read_text())["entries"][15:]
        self.assertEqual([r["arabic"] for r in rows], list(map(N,["اِكْتَسَحَ","اِكْتَظَّ"])))
        self.assertEqual(rows[0]["example_evidence"],["printed_source_example","editorial_example_i3rab_reviewed"])
        self.assertEqual(rows[1]["example_evidence"],["printed_source_example"] * 2)
        other = json.loads((DATA / "entries_advanced_astronomy_20261025.json").read_text())["entries"]
        d = next(r for r in other if r["id"] == "editorial_astronomy_20261025_063")
        self.assertIn(N("اكْتَشَفَ الْبَاحِثُ جِرْمًا جَدِيدًا."),d["examples_ar"])
        self.assertEqual(d["example_evidence"].count("printed_source_example"),2)
        for r in rows+[d]:
            self.assertEqual(r["source_provenance"]["pdf_page"],58)
            self.assertEqual(r["source_provenance"]["printed_page"],54)
