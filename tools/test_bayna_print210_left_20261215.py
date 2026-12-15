import json
import unicodedata
import unittest
from pathlib import Path


class Print210LeftTest(unittest.TestCase):
    def test_scoped_headwords_readings_and_old_ids(self):
        d = Path("assets/data")
        n = lambda s: unicodedata.normalize("NFC", s)
        def obj(f):
            return json.loads((d / f).read_text())
        def stable(f, ident):
            return next(e for e in obj(f)["entries"] if e["id"] == ident)
        f = "entries_bayna_print210_left_top_20261215.json"
        self.assertIn(f"assets/data/{f}", obj("corpus_manifest.json")["files"])
        rows = obj(f)["entries"]
        self.assertEqual([x["arabic"] for x in rows], list(map(n, [
            "ضَمُرَ", "ضِمْنَ", "ضَنَّ", "ضَنْكٌ", "ضَنِينٌ", "ضَوَابِطُ", "ضَوَارٍ",
        ])))
        self.assertTrue(rows[0]["examples_ar"][1].endswith(n("وَعَلَى كُلِّ ضَامِرٍ")))
        self.assertIn(n("بِظَنِينٍ"), rows[2]["usage_note_ar"])
        self.assertEqual(rows[3]["example_evidence"][1], "printed_quran_full_verse")
        self.assertEqual(rows[-2]["source_provenance"]["cross_reference"], n("ضَابِطٌ"))
        self.assertEqual(rows[-1]["source_provenance"]["cross_reference"], n("ضَارٍ"))
        for f, ident in [("entries.json", "l2u04_038"), ("entries_advanced_astronomy_20261025.json", "editorial_astronomy_20261025_039")]:
            self.assertEqual(stable(f, ident)["source_provenance"]["cross_reference"], n("ضَاءَ"))
