import json
import unicodedata
import unittest
from pathlib import Path


class Print212LeftTest(unittest.TestCase):
    def test_scoped_headwords_and_cross_page_quote(self):
        d = Path("assets/data")
        n = lambda s: unicodedata.normalize("NFC", s)
        def obj(f):
            return json.loads((d / f).read_text())
        def stable(f, ident):
            return next(e for e in obj(f)["entries"] if e["id"] == ident)
        f = "entries_bayna_print212_left_top_20261215.json"
        self.assertIn(f"assets/data/{f}", obj("corpus_manifest.json")["files"])
        rows = obj(f)["entries"]
        self.assertEqual([x["arabic"] for x in rows], list(map(n, [
            "طَائِلٌ", "طَاحَ", "طَاشَ", "طَاعَ",
        ])))
        self.assertIn(n("يَطُوحُ"), rows[1]["grammar"][0])
        self.assertIn(n("يَطِيحُ"), rows[1]["grammar"][0])
        stamp = stable("entries.json", "l1u12_008")
        self.assertEqual(n(stamp["arabic"]), n("طَابَعٌ"))
        self.assertEqual(stamp["source_provenance"]["printed_headword"], n("طَابِعٌ"))
        self.assertEqual(rows[-1]["source_provenance"]["example_continuation_pdf_page"], 217)
        self.assertEqual(rows[-1]["example_evidence"][0], "printed_quran_full_verse_related_verb")
        fly = stable("entries.json", "l1u8_024")
        self.assertTrue(fly["examples_ar"][2].endswith(n("مَا فَرَّطْنَا فِي الْكِتَابِ مِنْ شَيْءٍ")))
