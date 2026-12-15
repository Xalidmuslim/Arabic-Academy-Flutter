import json
import unicodedata
import unittest
from pathlib import Path


class Print210RightTest(unittest.TestCase):
    def test_scoped_headwords_and_quote_boundaries(self):
        d = Path("assets/data")
        n = lambda s: unicodedata.normalize("NFC", s)
        def obj(f):
            return json.loads((d / f).read_text())
        def stable(f, ident):
            return next(e for e in obj(f)["entries"] if e["id"] == ident)
        f = "entries_bayna_print210_right_top_20261215.json"
        self.assertIn(f"assets/data/{f}", obj("corpus_manifest.json")["files"])
        rows = obj(f)["entries"]
        self.assertEqual([x["arabic"] for x in rows], list(map(n, [
            "ضِفْدَعٌ", "ضَفِيرَةٌ", "ضَلَّ", "ضِلْعٌ", "ضُلُوعٌ", "ضَمَدَ",
        ])))
        self.assertTrue(rows[0]["examples_ar"][1].endswith(n("وَالضَّفَادِعَ")))
        self.assertEqual(rows[2]["examples_ar"][0], n("قَدْ ضَلُّوا وَمَا كَانُوا مُهْتَدِينَ"))
        self.assertEqual(rows[4]["source_provenance"]["cross_reference"], n("ضِلْعٌ"))
        self.assertIn(n("يَضْمُدُ"), rows[-1]["grammar"][0])
        self.assertIn(n("يَضْمِدُ"), rows[-1]["grammar"][0])
        join = stable("entries_bayna_textbook_v2u03_20261210.json", "bayna_textbook_v2u03_037")
        self.assertEqual(join["examples_ar"][2], n("وَاضْمُمْ إِلَيْكَ جَنَاحَكَ"))
        damma = stable("entries_nouns_education_20261025.json", "ind_noun_education_20261025_124")
        self.assertEqual(damma["examples_ar"][0], n("جَاءَ الطَّالِبُ."))
