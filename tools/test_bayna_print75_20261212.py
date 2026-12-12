from pathlib import Path
import json
import unittest
import unicodedata as U

D = Path(__file__).resolve().parents[1] / "assets/data"
N = lambda x: U.normalize("NFC", x)

def read(file,id):
    return next(e for e in json.loads((D / file).read_text())["entries"] if e["id"] == id)

class Printed75Test(unittest.TestCase):
    def test_right_opening_preserves_the_distinct_entries_and_source_boundaries(self):
        a=read("entries_verbs_social_20261025.json","editorial_verbs_social_20261025_101")
        b=read("entries_level3_03_04.json","l3u04_019")
        c=read("entries_bayna_textbook_v3u03_20261210.json","bayna_textbook_v3u03_015")
        d=read("entries.json","l2u06_010")
        e=read("entries_level3_01_02.json","l3u01_026")
        for r in (a,b,c,d,e):
            self.assertEqual((r["source_provenance"]["printed_page"],r["source_provenance"]["pdf_page"]),(75,79))
        self.assertEqual(a["example_evidence"][:3],["printed_source_example"]*3)
        self.assertEqual(b["example_evidence"],["editorial_example_i3rab_reviewed"])
        self.assertEqual(c["examples_ar"][1],N("﴿أَنِ اقْذِفِيهِ فِي التَّابُوتِ فَاقْذِفِيهِ فِي الْيَمِّ﴾"))
        self.assertEqual(c["book_reference"]["printed_glossary_position"],15)
        self.assertIn(N("تَاجِرَيْنِ"),d["examples_ar"][0])
        self.assertEqual(e["example_evidence"][:3],["printed_source_example"]*3)
        self.assertEqual(read("entries_nouns_time_planning_20261026.json","editorial_time_20261026_021")["arabic"],e["arabic"])
