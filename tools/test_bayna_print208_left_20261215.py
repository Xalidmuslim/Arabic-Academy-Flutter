import json
import unicodedata
import unittest
from pathlib import Path


class Print208LeftTest(unittest.TestCase):
    def test_scoped_headwords_and_cross_page_examples(self):
        d = Path("assets/data")
        n = lambda s: unicodedata.normalize("NFC", s)
        def obj(f):
            return json.loads((d / f).read_text())
        def stable(f, ident):
            return next(e for e in obj(f)["entries"] if e["id"] == ident)
        f = "entries_bayna_print208_left_top_20261215.json"
        self.assertIn(f"assets/data/{f}", obj("corpus_manifest.json")["files"])
        rows = obj(f)["entries"]
        self.assertEqual([x["arabic"] for x in rows], list(map(n, [
            "ضَحْلٌ", "ضِخَامٌ", "ضَخْمٌ", "ضُرٌّ", "ضَرَّاءُ", "ضَرَائِبُ",
        ])))
        self.assertEqual(rows[1]["source_provenance"]["cross_reference"], n("ضَخْمٌ"))
        self.assertEqual(rows[-1]["source_provenance"]["cross_reference"], n("ضَرِيبَةٌ"))
        laugh = stable("entries_level3_07_08.json", "l3u08_006")
        self.assertEqual(laugh["source_provenance"]["printed_headword"], n("ضَحِكٌ"))
        self.assertEqual(laugh["source_provenance"]["cross_reference"], n("ضَحِكَ"))
        hit = stable("entries_level3_11_12.json", "l3u11_028")
        self.assertEqual(hit["source_provenance"]["example_continuation_pdf_page"], 213)
        self.assertEqual(hit["examples_ar"][:3], list(map(n, [
            "فَقُلْنَا اضْرِبْ بِعَصَاكَ الْحَجَرَ",
            "وَضَرَبَ لَنَا مَثَلًا وَنَسِيَ خَلْقَهُ",
            "كَذَلِكَ يَضْرِبُ اللَّهُ الْأَمْثَالَ",
        ])))
