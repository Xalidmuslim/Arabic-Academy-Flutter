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

    def test_right_tail_matches_the_print_and_carries_talin_across_columns(self):
        a=read("entries_bayna_textbook_v1u6_20261209.json","bayna_textbook_v1u6_009")
        b=read("entries_bayna_print75_20261212.json","bayna_print75_20261212_007")
        c=read("entries_bayna_print75_20261212.json","bayna_print75_20261212_008")
        self.assertIn(N("الْيَوْمَ التَّاسِعَ"),a["examples_ar"][0])
        self.assertIn(N("ظَنَّهُ ذَا قِيمَةٍ"),b["examples_ar"][0])
        self.assertEqual(c["arabic"],N("تَالٍ"))
        self.assertEqual(c["example_evidence"],["printed_source_example"]*3)
        self.assertIn(N("وَبِالتَّالِي"),c["examples_ar"][2])

    def test_left_opening_keeps_the_quoted_verse_and_noun_example_scoped(self):
        a=read("entries_adjectives_context_20261025.json","ind_adjective_context_20261025_051")
        b=read("entries_bayna_textbook_v2u07_20261210.json","bayna_textbook_v2u07_017")
        c=read("entries_bayna_print75_20261212.json","bayna_print75_20261212_011")
        d=read("entries.json","level1_topic1_040")
        for r in (a,b,c,d):
            self.assertEqual((r["source_provenance"]["printed_page"],r["source_provenance"]["pdf_page"]),(75,79))
        self.assertIn(N("لَا تَشْتَرِ"),a["examples_ar"][1])
        self.assertIn(N("عِلْمٍ تَامٍّ"),b["examples_ar"][0])
        self.assertIn(N("يَتِيهُ"),c["grammar"][0])
        self.assertIn(N("يَتُوهُ"),c["grammar"][0])
        self.assertEqual(c["examples_ar"][1],N("﴿يَتِيهُونَ فِي الْأَرْضِ فَلَا تَأْسَ عَلَى الْقَوْمِ الْفَاسِقِينَ﴾"))
        self.assertTrue(d["examples_ar"][1].startswith(N("تَبَادُلُ الْهَدَايَا")))
        self.assertEqual(d["source_chapter_order"],40)

    def test_left_middle_preserves_the_two_homographic_verb_readings_and_references(self):
        a=read("entries_level3_13_14.json","l3u14_033")
        b=read("entries_bayna_textbook_v2u16_20261210.json","bayna_textbook_v2u16_017")
        c=read("entries_bayna_textbook_v3u13_20261210.json","bayna_textbook_v3u13_015")
        d=read("entries_bayna_textbook_v4u08_20261211.json","bayna_textbook_v4u08_018")
        self.assertIn(N("بِالْعُودِ وَالصَّنْدَلِ"),a["examples_ar"][1])
        self.assertEqual(b["source_provenance"]["cross_reference"],N("بَذَّرَ"))
        self.assertEqual(c["examples_ar"][0],N("﴿إِذْ تَبَرَّأَ الَّذِينَ اتُّبِعُوا مِنَ الَّذِينَ اتَّبَعُوا﴾"))
        self.assertEqual(d["source_provenance"]["cross_reference"],N("تَبَرَّجَ"))
        self.assertEqual(d["example_evidence"],["editorial_example_i3rab_reviewed"])

    def test_left_tail_counts_donation_once_and_separates_its_masdar(self):
        a=read("entries_bayna_print75_20261212.json","bayna_print75_20261212_016")
        b=read("entries_bayna_print75_20261212.json","bayna_print75_20261212_017")
        c=read("entries_bayna_print75_20261212.json","bayna_print75_20261212_018")
        self.assertEqual(a["examples_ar"][1],N("﴿وَلَا تَبَرَّجْنَ تَبَرُّجَ الْجَاهِلِيَّةِ الْأُولَى﴾"))
        self.assertEqual(b["example_evidence"],["editorial_example_i3rab_reviewed"])
        self.assertEqual(c["source_provenance"]["printed_page"],75)
        self.assertEqual(c["source_provenance"]["continued_example_pdf_page"],80)
        self.assertTrue(c["examples_ar"][0].endswith(N("لِبِنَاءِ الْمَسْجِدِ.")))
        m=read("entries_nouns_community_20261025.json","ind_noun_community_20261026_034")
        self.assertNotEqual(N(m["arabic"]),c["arabic"])
