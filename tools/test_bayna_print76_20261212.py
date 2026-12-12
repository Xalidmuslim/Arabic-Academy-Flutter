import json
from pathlib import Path
import unittest
import unicodedata as U

D = Path(__file__).resolve().parents[1] / "assets/data"
N = lambda x: U.normalize("NFC", x)

def read(f,i):
    return next(e for e in json.loads((D / f).read_text())["entries"] if e["id"] == i)

class Printed76Test(unittest.TestCase):
    def test_right_opening_preserves_the_masdar_and_quote(self):
        a=read("entries_bayna_print76_20261212.json","bayna_print76_20261212_001")
        b=read("entries_bayna_print76_20261212.json","bayna_print76_20261212_002")
        c=read("entries_daily_food_20261025.json","editorial_daily_food_20261025_020")
        d=read("entries_bayna_textbook_v3u16_20261208.json","bayna_textbook_v3u16_018")
        for r in (a,b,c,d):
            self.assertEqual((r["source_provenance"]["printed_page"],r["source_provenance"]["pdf_page"]),(76,80))
        self.assertEqual(a["source_provenance"]["cross_reference"],N("تَبَرَّمَ"))
        self.assertEqual(b["example_evidence"],["printed_source_example"]*2)
        self.assertEqual(c["source_provenance"]["cross_reference"],N("بَرَّدَ"))
        self.assertEqual(d["examples_ar"][0],N("﴿فَتَبَسَّمَ ضَاحِكًا مِنْ قَوْلِهَا﴾"))

    def test_right_middle_preserves_distinct_homographs_and_the_printed_variant(self):
        a=read("entries_bayna_textbook_v4u06_20261211.json","bayna_textbook_v4u06_007")
        b=read("entries_bayna_print76_20261212.json","bayna_print76_20261212_006")
        c=read("entries_bayna_print76_20261212.json","bayna_print76_20261212_007")
        d=read("entries_bayna_textbook_v4u01_20261210.json","bayna_textbook_v4u01_021")
        self.assertIn(N("تَبِعَ دِينَكُمْ"),a["examples_ar"][2])
        self.assertIn(N("لَكُمْ تَبَعًا"),b["examples_ar"][0])
        self.assertIn(N("الْكُوفَةِ"),b["usage_note_ar"])
        self.assertEqual(c["arabic"],N("تَبِعَةٌ"))
        self.assertEqual(d["arabic"],N("تَبْغٌ"))
        self.assertEqual(d["source_provenance"]["printed_headword"],N("تِبْغٌ"))

    def test_right_tail_distinguishes_succession_and_following(self):
        a=read("entries_rights_procedures_20261025.json","editorial_procedures_20261025_012")
        b=read("entries_bayna_textbook_v3u07_20261210.json","bayna_textbook_v3u07_011")
        c=read("entries_advanced_verbs_20261025.json","l4independent_20261025_b_036")
        d=read("entries_bayna_print76_20261212.json","bayna_print76_20261212_012")
        e=read("entries_bayna_print76_20261212.json","bayna_print76_20261212_013")
        self.assertEqual(a["source_provenance"]["cross_reference"],N("بَلَّغَ"))
        self.assertEqual(b["source_provenance"]["related_headword"],N("بَالَ"))
        self.assertEqual(c["examples_ar"][1],N("﴿قَدْ تَبَيَّنَ الرُّشْدُ مِنَ الْغَيِّ﴾"))
        self.assertEqual(d["arabic"],N("تَتَابَعَ"))
        self.assertEqual(e["arabic"],N("تَتَبَّعَ"))
        self.assertTrue(e["source_provenance"]["example_continues_in_left_column"])

    def test_left_opening_tracks_four_cross_references_without_claiming_printed_examples(self):
        for file,id,lemma in (
            ("entries_advanced_institutions_20261025_b.json","editorial_institution_20261025_b_035","تَتَبَّعَ"),
            ("entries_practical_crafts_20261025.json","editorial_crafts_20261025_033","ثَبَّتَ"),
            ("entries_emotional_literacy_20261025.json","editorial_emotional_20261025_022","ثَبَّطَ"),
            ("entries_level2_09_10.json","l2u09_019","تَجَرَ"),
        ):
            e=read(file,id)
            self.assertEqual(e["source_provenance"]["cross_reference"],N(lemma))
            self.assertTrue(e["examples_ar"])
            self.assertEqual(set(e["example_evidence"]),{"editorial_example_i3rab_reviewed"})

    def test_left_middle_distinguishes_ignoring_responding_and_passing(self):
        new = "entries_bayna_print76_20261212.json"
        a = read(new, "bayna_print76_20261212_018")
        b = read(new, "bayna_print76_20261212_019")
        c = read("entries_bayna_textbook_v3u13_20261210.json", "bayna_textbook_v3u13_016")
        d = read("entries_advanced_verbs_20261025.json", "l4independent_20261025_b_014")
        e = read("entries_verbs_nature_20261025.json", "editorial_verbs_nature_20261025_014")
        for r in (a, b, c, d):
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (76, 80))
        self.assertEqual(a["source_provenance"]["cross_reference"], b["arabic"])
        self.assertEqual(a["example_evidence"], ["editorial_example_i3rab_reviewed"])
        self.assertEqual(b["example_evidence"], ["printed_source_example"] * 2)
        self.assertIn(N("مَعَ طَلَبِي"), c["examples_ar"][0])
        self.assertEqual(c["book_references"][0]["chapter"], 13)
        self.assertEqual(d["arabic"], e["arabic"])
        self.assertIn(N("وَنَتَجَاوَزُ عَنْ سَيِّئَاتِهِمْ"), d["examples_ar"][1])
        self.assertEqual(d["example_evidence"][:4], ["printed_source_example"] * 4)

    def test_left_tail_preserves_trade_quote_and_experience_card(self):
        new = "entries_bayna_print76_20261212.json"
        a = read(new, "bayna_print76_20261212_022")
        b = read(new, "bayna_print76_20261212_023")
        c = read("entries.json", "l2u05_005")
        for r in (a, b, c):
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (76, 80))
        self.assertIn(N("فِرْعَوْنُ عَلَى عِبَادِ اللَّهِ"), a["examples_ar"][0])
        self.assertEqual(b["examples_ar"][2], N("﴿يَرْجُونَ تِجَارَةً لَنْ تَبُورَ﴾"))
        self.assertIn(N("تَجَارِبُ"), c["grammar"][0])
        self.assertEqual(c["example_evidence"][:2], ["printed_source_example"] * 2)
        self.assertTrue(any(x.get("printed_glossary_page") == 434 for x in c["book_references"]))
