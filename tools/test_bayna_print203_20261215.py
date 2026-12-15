import json
import unicodedata
import unittest
from pathlib import Path


class Print203Test(unittest.TestCase):
    def test_scoped_examples_continuations_and_distinct_homographs(self):
        d = Path("assets/data")
        n = lambda s: unicodedata.normalize("NFC", s)
        def obj(f):
            return json.loads((d / f).read_text())
        def stable(f, ident):
            return next(e for e in obj(f)["entries"] if e["id"] == ident)
        def page(col):
            f = f"entries_bayna_print203_{col}_top_20261215.json"
            self.assertIn(f"assets/data/{f}", obj("corpus_manifest.json")["files"])
            return obj(f)["entries"]
        right, left = page("right"), page("left")
        self.assertEqual([x["arabic"] for x in right], list(map(n, [
            "صَفَعَ", "صُفُوفٌ", "صَفَّى", "صَقْرٌ", "صُقُورٌ", "صَكَّ",
        ])))
        self.assertEqual([x["arabic"] for x in left], list(map(n, ["صَلَبَ", "صِلَةٌ"])))
        self.assertEqual(right[1]["source_provenance"]["cross_reference"], n("صَفٌّ"))
        self.assertEqual(right[4]["source_provenance"]["cross_reference"], n("صَقْرٌ"))
        self.assertEqual(right[-1]["source_provenance"]["example_continuation_print_column"], "left")
        self.assertEqual(right[-1]["examples_ar"][0], n("فَأَقْبَلَتِ امْرَأَتُهُ فِي صَرَّةٍ فَصَكَّتْ وَجْهَهَا وَقَالَتْ عَجُوزٌ عَقِيمٌ"))
        self.assertEqual(stable("entries_nouns_commerce_20261025.json", "ind_noun_commerce_20261026_147")["arabic"], n("صَكٌّ"))
        self.assertIn(n("وَمَا صَلَبُوهُ وَلَكِنْ شُبِّهَ لَهُمْ"), left[0]["examples_ar"][1])
        prayer = stable("entries.json", "l1u4_001")
        self.assertEqual(prayer["source_provenance"]["quran_reference"], "2:238")
        sound = stable("entries.json", "l1u6_015")
        self.assertEqual(sound["arabic"], n("صَلَحَ"))
        self.assertEqual(sound["source_provenance"]["example_continuation_pdf_page"], 208)
        self.assertTrue(sound["examples_ar"][0].endswith(n("مِنْ آبَائِهِمْ")))
