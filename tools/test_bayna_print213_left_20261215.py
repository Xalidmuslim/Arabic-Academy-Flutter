import json
import unicodedata
import unittest
from pathlib import Path


class Print213LeftTest(unittest.TestCase):
    def test_scoped_headwords_and_existing_ids(self):
        d = Path("assets/data")
        n = lambda s: unicodedata.normalize("NFC", s)
        def obj(f):
            return json.loads((d / f).read_text())
        def stable(f, ident):
            return next(e for e in obj(f)["entries"] if e["id"] == ident)
        f = "entries_bayna_print213_left_top_20261215.json"
        self.assertIn(f"assets/data/{f}", obj("corpus_manifest.json")["files"])
        rows = obj(f)["entries"]
        self.assertEqual([x["arabic"] for x in rows], list(map(n, [
            "طَامَّةٌ", "طَاوُوسٌ", "طَبَاشِيرُ",
        ])))
        self.assertEqual(rows[0]["examples_ar"][1], n("فَإِذَا جَاءَتِ الطَّامَّةُ الْكُبْرَى"))
        self.assertIn(n("طَبْشُورَةٌ"), rows[2]["grammar"][0])
        student = stable("entries.json", "demo7")
        self.assertEqual(student["examples_ar"][1], n("ضَعُفَ الطَّالِبُ وَالْمَطْلُوبُ"))
        reader = stable("entries_bayna_textbook_v4u05_20261211.json", "bayna_textbook_v4u05_030")
        self.assertEqual(reader["source_provenance"]["printed_headword"], n("طَالَعَ"))
        cook = stable("entries_editorial_culinary_20261026.json", "editorial_culinary_20261026_004")
        self.assertEqual(cook["source_provenance"]["printed_headword"], n("طَاهٍ"))
        self.assertFalse(cook["visual_verification"]["editorial_case_ending_not_printed"])
        natures = stable("entries_bayna_textbook_v3u10_20261210.json", "bayna_textbook_v3u10_035")
        self.assertEqual(natures["source_provenance"]["cross_reference"], n("طَبِيعَةٌ"))
