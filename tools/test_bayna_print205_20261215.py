import json
import unicodedata
import unittest
from pathlib import Path


class Print205Test(unittest.TestCase):
    def test_scoped_senses_and_quotation_bounds(self):
        d = Path("assets/data")
        n = lambda s: unicodedata.normalize("NFC", s)
        def obj(f):
            return json.loads((d / f).read_text())
        def stable(f, ident):
            return next(e for e in obj(f)["entries"] if e["id"] == ident)
        def page(col):
            f = f"entries_bayna_print205_{col}_top_20261215.json"
            self.assertIn(f"assets/data/{f}", obj("corpus_manifest.json")["files"])
            return obj(f)["entries"]
        right, left = page("right"), page("left")
        self.assertEqual([x["arabic"] for x in right], list(map(n, [
            "صَنَمٌ", "صِنْوٌ", "صِنْوَانٌ", "صَهِبَ", "صَهَرَ", "صَهِيلٌ", "صَهْيُونِيٌّ",
        ])))
        self.assertEqual([x["arabic"] for x in left], list(map(n, ["صَوَاعِقُ", "صَوَامِعُ", "صَوَّتَ", "صَوَّرَ"])))
        self.assertEqual(right[2]["source_provenance"]["cross_reference"], n("صِنْوٌ"))
        self.assertEqual(right[1]["example_evidence"][0], "printed_quran_excerpt")
        self.assertTrue(right[1]["examples_ar"][0].endswith(n("فِي الْأُكُلِ")))
        self.assertEqual(right[4]["examples_ar"][1], n("يُصْهَرُ بِهِ مَا فِي بُطُونِهِمْ وَالْجُلُودُ"))
        self.assertEqual(right[-1]["source_provenance"]["printed_page"], 205)
        self.assertEqual(left[1]["source_provenance"]["cross_reference"], n("صَوْمَعَةٌ"))
        self.assertTrue(left[-1]["examples_ar"][1].endswith(n("فِي الْأَرْحَامِ")))
        correctness = stable("entries_bayna_textbook_v4u06_20261211.json", "bayna_textbook_v4u06_025")
        self.assertEqual(correctness["source_provenance"]["example_continuation_print_column"], "left")
        self.assertEqual(correctness["example_evidence"][1], "printed_quran_full_verse")
        photo = stable("entries.json", "level1_topic1_023")
        self.assertEqual(photo["arabic"], n("صُورَةٌ"))
        self.assertIn(n("وَثِيقَةِ التَّخَرُّجِ"), photo["examples_ar"][2])
