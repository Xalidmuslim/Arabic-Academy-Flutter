import json
from pathlib import Path
import unittest
import unicodedata as U

D = Path(__file__).resolve().parents[1] / "assets/data"
N = lambda x: U.normalize("NFC", x)

def read(f, i):
    return next(e for e in json.loads((D / f).read_text())["entries"] if e["id"] == i)

class Printed77Test(unittest.TestCase):
    def test_right_opening_preserves_quotes_and_textbook_witness(self):
        new = "entries_bayna_print77_20261212.json"
        a = read(new, "bayna_print77_20261212_001")
        b = read("entries_adjectives_cognition_20261025.json", "ind_adjective_cognition_20261025_062")
        c = read(new, "bayna_print77_20261212_003")
        d = read(new, "bayna_print77_20261212_004")
        for r in (a, b, c, d):
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (77, 81))
        self.assertEqual(a["examples_ar"][1], N("﴿يَتَجَرَّعُهُ وَلَا يَكَادُ يُسِيغُهُ﴾"))
        self.assertEqual(d["examples_ar"][1], N("﴿فَلَمَّا تَجَلَّى رَبُّهُ لِلْجَبَلِ جَعَلَهُ دَكًّا﴾"))
        self.assertEqual(b["book_references"][0]["printed_glossary_page"], 435)
        self.assertEqual(b["example_evidence"], ["printed_source_example", "editorial_example_i3rab_reviewed"])
        self.assertIn(N("لِيَصِلَ إِلَى الْمَدِينَةِ"), c["examples_ar"][0])

    def test_right_middle_keeps_cross_reference_and_government(self):
        a = read("entries_bayna_textbook_v2u16_20261210.json", "bayna_textbook_v2u16_019")
        b = read("entries_level2_09_10.json", "l2u10_029")
        c = read("entries.json", "l2u04_043")
        d = read("entries_bayna_print77_20261212.json", "bayna_print77_20261212_008")
        for r in (a, b, c, d):
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (77, 81))
        self.assertEqual(a["source_provenance"]["cross_reference"], N("جَمَّلَ"))
        self.assertEqual(set(a["example_evidence"]), {"editorial_example_i3rab_reviewed"})
        self.assertEqual(b["examples_ar"][1], N("﴿وَيَتَجَنَّبُهَا الْأَشْقَى﴾"))
        self.assertEqual(c["book_references"][-1]["printed_lesson_page"], 245)
        self.assertIn(N("تَحَاشَ"), d["grammar"][0])

    def test_right_tail_distinguishes_three_headwords_and_preserves_quote(self):
        new = "entries_bayna_print77_20261212.json"
        a = read(new, "bayna_print77_20261212_009")
        b = read(new, "bayna_print77_20261212_010")
        c = read("entries.json", "l1u10_021")
        for r in (a, b, c):
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (77, 81))
        self.assertIn(N("مَعَ"), a["grammar"][0])
        self.assertIn(N("عَلَى"), b["grammar"][0])
        self.assertIn(N("مِنْ تَحْتُ"), c["grammar"][0])
        self.assertEqual(c["examples_ar"][1], N("﴿لَهُ مَا فِي السَّمَاوَاتِ وَمَا فِي الْأَرْضِ وَمَا بَيْنَهُمَا وَمَا تَحْتَ الثَّرَى﴾"))
        self.assertEqual(c["example_evidence"], ["printed_source_example"] * 3 + ["editorial_example_i3rab_reviewed"])

    def test_left_opening_distinguishes_modernizing_specifying_and_warning(self):
        a = read("entries_bayna_textbook_v3u01_20261210.json", "bayna_textbook_v3u01_008")
        b = read("entries_level4_draft_03_04.json", "l4draft03_022")
        c = read("entries_bayna_print77_20261212.json", "bayna_print77_20261212_014")
        d = read("entries_practical_crafts_20261025.json", "editorial_crafts_20261025_046")
        for r in (a, b, c, d):
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (77, 81))
        self.assertIn(N("تَحْدِيثِ الْمَصَانِعِ"), b["examples_ar"][0])
        self.assertEqual(c["source_provenance"]["cross_reference"], N("حَدَّدَ"))
        self.assertEqual(c["example_evidence"], ["editorial_example_i3rab_reviewed"])
        self.assertEqual(d["examples_ar"][2], N("﴿وَيُحَذِّرُكُمُ اللَّهُ نَفْسَهُ﴾"))
        self.assertEqual(d["book_references"][0]["printed_glossary_page"], 201)

    def test_left_middle_distinguishes_motion_and_the_two_search_patterns(self):
        new = "entries_bayna_print77_20261212.json"
        a = read(new, "bayna_print77_20261212_016")
        b = read(new, "bayna_print77_20261212_017")
        c = read("entries_advanced_verbs_20261025.json", "l4independent_20261025_b_010")
        d = read("entries_bayna_textbook_v3u10_20261210.json", "bayna_textbook_v3u10_017")
        for r in (a, b, c, d):
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (77, 81))
        self.assertIn(N("مِنَ الْخُرُوجِ"), a["examples_ar"][1])
        self.assertIn(N("سَكَنَ"), b["antonyms"][0])
        self.assertIn(N("عَنِ الْمُتَّهَمِ"), c["examples_ar"][0])
        self.assertIn(N("تَتَحَرَّى الدِّقَّةَ"), c["examples_ar"][1])
        self.assertIn(N("ح ر و"), c["grammar"][0])
        self.assertEqual(d["source_provenance"]["cross_reference"], N("حَرَّشَ"))
        self.assertEqual(d["example_evidence"], ["editorial_example_i3rab_reviewed"])

    def test_left_lower_tracks_three_refs_and_two_senses_of_tahassasa(self):
        a = read("entries_advanced_research_editing_20261025.json", "l4independent_20261025_a_041")
        b = read("entries_bayna_textbook_v4u16_20261212.json", "bayna_textbook_v4u16_015")
        c = read("entries_bayna_textbook_v4u01_20261210.json", "bayna_textbook_v4u01_022")
        d = read("entries_bayna_print77_20261212.json", "bayna_print77_20261212_023")
        for r in (a, b, c, d):
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (77, 81))
        for r, verb in ((a, "حَرَّفَ"), (b, "حَرَّكَ"), (c, "حَرَّمَ")):
            self.assertEqual(r["source_provenance"]["cross_reference"], N(verb))
            self.assertEqual(set(r["example_evidence"]), {"editorial_example_i3rab_reviewed"})
        self.assertIn(N("الْجِدَارَ"), d["examples_ar"][0])
        self.assertEqual(d["examples_ar"][1], N("﴿يَا بَنِيَّ اذْهَبُوا فَتَحَسَّسُوا مِنْ يُوسُفَ وَأَخِيهِ﴾"))
        self.assertEqual(d["example_evidence"], ["printed_source_example"] * 2)

    def test_left_tail_completes_printed_page_without_false_examples(self):
        a = read("entries_level4_draft_03_04.json", "l4draft03_023")
        b = read("entries_bayna_textbook_v4u06_20261211.json", "bayna_textbook_v4u06_008")
        for r, verb in ((a, "حَسَّنَ"), (b, "حَصَّلَ")):
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (77, 81))
            self.assertEqual(r["source_provenance"]["cross_reference"], N(verb))
            self.assertEqual(set(r["example_evidence"]), {"editorial_example_i3rab_reviewed"})
        self.assertIn(N("تَحْسِينِ السُّرْعَةِ"), a["examples_ar"][0])
        self.assertIn(N("تَحْصِيلَ الرُّسُومِ"), b["examples_ar"][1])
        self.assertTrue(b["book_references"])
