import json
import unicodedata
import unittest
from pathlib import Path


class Print209RightTest(unittest.TestCase):
    def test_scoped_headwords_and_disputed_form(self):
        d = Path("assets/data")
        n = lambda s: unicodedata.normalize("NFC", s)
        def obj(f):
            return json.loads((d / f).read_text())
        def stable(f, ident):
            return next(e for e in obj(f)["entries"] if e["id"] == ident)
        f = "entries_bayna_print209_right_top_20261215.json"
        self.assertIn(f"assets/data/{f}", obj("corpus_manifest.json")["files"])
        rows = obj(f)["entries"]
        self.assertEqual([x["arabic"] for x in rows], list(map(n, [
            "ضِرْسٌ", "ضَرَطَ", "ضُرُوعٌ", "ضَرِيرٌ", "ضَعْضَعَ", "ضَعُفَ",
        ])))
        self.assertIn(n("يَضْرُطُ"), rows[1]["examples_ar"][0])
        self.assertIn(n("يَضْرِطُ"), rows[1]["source_provenance"]["print_form_discrepancy"])
        self.assertIn("authority_open", rows[1]["visual_verification"]["form_review_status"])
        self.assertEqual(rows[2]["source_provenance"]["cross_reference"], n("ضَرْعٌ"))
        self.assertEqual(rows[4]["example_evidence"][0], "printed_source_example_related_verb")
        self.assertEqual(rows[5]["examples_ar"][:2], list(map(n, [
            "ضَعُفَ الطَّالِبُ وَالْمَطْلُوبُ", "اللَّهُ الَّذِي خَلَقَكُمْ مِنْ ضَعْفٍ",
        ])))
        self.assertEqual(rows[5]["source_provenance"]["example_continuation_column"], "left")
        hit = stable("entries_bayna_textbook_v3u09_20261210.json", "bayna_textbook_v3u09_034")
        self.assertEqual(hit["source_provenance"]["cross_reference"], n("ضَرَبَ"))
        harm = stable("entries_level4_draft_01_02.json", "l4draft02_022")
        self.assertEqual(harm["examples_ar"][:2], list(map(n, ["لَا ضَرَرَ وَلَا ضِرَارَ", "غَيْرُ أُولِي الضَّرَرِ"])))
        self.assertEqual(harm["example_evidence"][0], "printed_source_hadith_excerpt")
