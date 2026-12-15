import json
import unicodedata
import unittest
from pathlib import Path


class Print214RightTest(unittest.TestCase):
    def test_scoped_headwords_and_existing_distinctions(self):
        d = Path("assets/data")
        n = lambda s: unicodedata.normalize("NFC", s)
        def obj(f):
            return json.loads((d / f).read_text())
        def stable(f, ident):
            return next(e for e in obj(f)["entries"] if e["id"] == ident)
        f = "entries_bayna_print214_right_top_20261215.json"
        self.assertIn(f"assets/data/{f}", obj("corpus_manifest.json")["files"])
        rows = obj(f)["entries"]
        self.assertEqual([x["arabic"] for x in rows], list(map(n, ["طِبَاعٌ", "طِبْقًا"])))
        self.assertEqual(rows[0]["source_provenance"]["cross_reference"], n("طَبْعٌ"))
        self.assertFalse(rows[1]["visual_verification"]["editorial_case_ending_not_printed"])
        printer = stable("entries_level3_05_06.json", "l3u05_032")
        self.assertEqual(printer["examples_ar"][1], n("وَطَبَعَ اللَّهُ عَلَى قُلُوبِهِمْ فَهُمْ لَا يَعْلَمُونَ"))
        cook = stable("entries_bayna_textbook_v1u12_20261209.json", "bayna_textbook_v1u12_022")
        self.assertEqual(cook["source_provenance"]["cross_reference"], n("طَبَخَ"))
        act = stable("entries_bayna_textbook_v3u09_20261210.json", "bayna_textbook_v3u09_035")
        self.assertEqual(act["example_evidence"][1], "printed_source_example_related_masdar")
        for f, ident in [("entries.json", "l1u4_008"), ("entries_daily_food_20261025.json", "editorial_daily_food_20261025_036")]:
            dish = stable(f, ident)
            self.assertEqual(dish["source_provenance"]["printed_headword"], n("طَبَقٌ"))
