import json
from pathlib import Path
import unittest
import unicodedata as U

D = Path(__file__).resolve().parents[1] / "assets/data"
N = lambda x: U.normalize("NFC", x)

def read(f, i):
    return next(e for e in json.loads((D / f).read_text())["entries"] if e["id"] == i)

class Printed78Test(unittest.TestCase):
    def test_right_opening_preserves_the_printed_plural_and_distinguishes_causation(self):
        new = "entries_bayna_print78_20261212.json"
        a = read("entries_editorial_health_anatomy_20261027.json", "editorial_health_anatomy_20261027_181")
        b, c, d, e = (read(new, f"bayna_print78_20261212_{i:03d}") for i in range(2, 6))
        for r in (a, b, c, d, e):
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (78, 82))
        self.assertEqual(a["source_provenance"]["cross_reference"], N("حَصَّنَ"))
        self.assertIn(N("لَازِمٌ"), b["grammar"][0])
        self.assertEqual(c["source_provenance"]["cross_reference"], N("حَطَّمَ"))
        self.assertEqual(d["arabic"], N("تُحَفٌ"))
        self.assertEqual(d["source_provenance"]["cross_reference"], e["arabic"])
        self.assertNotEqual(d["id"], e["id"])
        self.assertIn(N("مِنَ التُّحَفِ"), e["examples_ar"][0])

    def test_right_middle_keeps_causation_and_control_roles_separate(self):
        a = read("entries_advanced_verbs_20261025.json", "l4independent_20261025_b_035")
        b = read("entries_level2_13_14.json", "l2u14_021")
        c = read("entries_bayna_textbook_v3u07_20261210.json", "bayna_textbook_v3u07_013")
        d = read("entries_bayna_print78_20261212.json", "bayna_print78_20261212_009")
        for r in (a, b, c, d):
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (78, 82))
        self.assertIn(N("مَا كُنْتُ أَخْشَاهُ"), a["examples_ar"][0])
        self.assertEqual(b["source_provenance"]["cross_reference"], N("حَقَّقَ"))
        self.assertEqual(c["source_provenance"]["cross_reference"], d["arabic"])
        self.assertNotEqual(c["arabic"], d["arabic"])
        self.assertIn(N("عَنْ بُعْدٍ"), d["examples_ar"][1])

    def test_right_lower_separates_cross_references_and_printed_paraphrase(self):
        a = read("entries.json", "l2u01_017")
        b = read("entries_bayna_textbook_v3u10_20261210.json", "bayna_textbook_v3u10_018")
        c = read("entries_bayna_print78_20261212.json", "bayna_print78_20261212_012")
        for r in (a, b, c):
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (78, 82))
        self.assertEqual(a["source_provenance"]["cross_reference"], N("حَلَّلَ"))
        self.assertEqual(b["source_provenance"]["cross_reference"], N("حَمَّلَ"))
        self.assertEqual(a["example_evidence"], ["editorial_example_i3rab_reviewed"])
        self.assertEqual(b["example_evidence"], ["editorial_example_i3rab_reviewed"])
        self.assertEqual(c["example_evidence"], ["printed_source_example"])
        self.assertIn("https://sunnah.com/bukhari:3", c["sources"])
        self.assertIn(N("وَلَا تُنْسَبُ بِتَمَامِهَا إِلَى الْحَدِيثِ"), c["usage_note_ar"])

    def test_right_tail_keeps_printed_greeting_forms_and_quote_limits(self):
        a = read("entries_bayna_textbook_v3u05_20261210.json", "bayna_textbook_v3u05_009")
        b = read("entries_daily_travel_20261025.json", "editorial_daily_travel_20261025_020")
        c = read("entries.json", "level1_topic1_001")
        for r in (a, b, c):
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (78, 82))
        self.assertIn(N("مِنَ الْمَدِينَةِ إِلَى الْقَرْيَةِ"), a["examples_ar"][0])
        self.assertEqual(b["source_provenance"]["cross_reference"], N("حَوَّلَ"))
        self.assertIn(N("تَحِيَّاتٌ» وَ«تَحَايَا"), c["grammar"][0])
        self.assertEqual(c["examples_ar"][1], N("التَّحِيَّاتُ لِلَّهِ وَالصَّلَوَاتُ."))
        self.assertEqual(c["examples_ar"][3], N("﴿وَإِذَا حُيِّيتُمْ بِتَحِيَّةٍ فَحَيُّوا بِأَحْسَنَ مِنْهَا أَوْ رُدُّوهَا﴾"))
        ov = next(e for e in json.loads((D / "reviewed_articles_v1.json").read_text())["entries"] if e["arabic"] == c["arabic"])
        self.assertIn("https://sunnah.com/bukhari:831", ov["source_urls"])
        self.assertEqual(ov["source_printed_page"], 78)

    def test_left_opening_links_the_two_verbal_nouns_and_keeps_fi(self):
        a = read("entries_daily_education_20261025.json", "editorial_daily_education_20261025_069")
        b = read("entries.json", "l2u05_036")
        c = read("entries_daily_food_20261025.json", "editorial_daily_food_20261025_059")
        d = read("entries.json", "l2u05_011")
        for r in (a, b, c, d):
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (78, 82))
        self.assertEqual(a["source_provenance"]["cross_reference"], b["arabic"])
        self.assertIn(N("فِي كُلِّيَّةِ الْعُلُومِ"), b["examples_ar"][0])
        self.assertIn(N("أَمْسِ"), b["examples_ar"][1])
        self.assertEqual(c["source_provenance"]["cross_reference"], N("خَزَّنَ"))
        self.assertEqual(d["source_provenance"]["cross_reference"], N("تَخَصَّصَ"))
        for r in (a, c, d):
            self.assertEqual(set(r["example_evidence"]), {"editorial_example_i3rab_reviewed"})

    def test_left_middle_preserves_printed_conditional_and_allocation(self):
        a = read("entries_verbs_learning_20261025.json", "editorial_verbs_learning_20261025_091")
        b = read("entries_advanced_research_editing_20261025.json", "l4independent_20261025_a_009")
        c = read("entries_bayna_print78_20261212.json", "bayna_print78_20261212_022")
        d = read("entries_level2_11_12.json", "l2u12_021")
        for r in (a, b, c, d):
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (78, 82))
        self.assertIn(N("فِي طِبِّ الْأَطْفَالِ"), a["examples_ar"][0])
        self.assertEqual(b["source_provenance"]["cross_reference"], N("خَصَّصَ"))
        self.assertEqual(d["source_provenance"]["cross_reference"], N("خَطَّطَ"))
        self.assertEqual(c["examples_ar"][1], N("﴿وَقَالُوا إِنْ نَتَّبِعِ الْهُدَى مَعَكَ نُتَخَطَّفْ مِنْ أَرْضِنَا﴾"))
        self.assertIn(N("مَجْزُومٌ مَبْنِيٌّ لِلْمَجْهُولِ"), c["usage_note_ar"])

    def test_left_lower_distinguishes_release_from_lag_and_printed_legacy_wording(self):
        a = read("entries_nouns_commerce_20261025.json", "ind_noun_commerce_20261026_030")
        b = read("entries_bayna_textbook_v4u10_20261211.json", "bayna_textbook_v4u10_012")
        c = read("entries_level2_09_10.json", "l2u10_026")
        d = read("entries_bayna_textbook_v4u02_20261211.json", "bayna_textbook_v4u02_024")
        for r in (a, b, c, d):
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (78, 82))
        self.assertEqual(a["source_provenance"]["cross_reference"], N("خَفَّضَ"))
        self.assertEqual(b["source_provenance"]["cross_reference"], c["arabic"])
        self.assertIn(N("مِنَ الْقَيْدِ"), c["examples_ar"][0])
        self.assertIn(N("طَالِبَانِ"), d["examples_ar"][0])
        self.assertIn(N("إِعَاقَةٌ ذِهْنِيَّةٌ"), d["usage_note_ar"])
        self.assertEqual(d["example_evidence"][:3], ["printed_source_example"] * 3)

    def test_left_tail_continuation_does_not_create_new_page_79_headword(self):
        new = "entries_bayna_print78_20261212.json"
        a, b, c = (read(new, f"bayna_print78_20261212_{i:03d}") for i in range(28, 31))
        for r in (a, b, c):
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (78, 82))
        self.assertEqual(a["source_provenance"]["cross_reference"], N("تَخَلَّفَ"))
        self.assertIn(N("الصُّفُوفَ"), b["examples_ar"][0])
        self.assertEqual(c["source_provenance"]["examples_continue_on_printed_page"], 79)
        self.assertEqual(c["source_provenance"]["examples_continue_on_pdf_page"], 83)
        self.assertEqual(c["examples_ar"][0], N("تَخَلَّى الْمَلِكُ عَنِ الْحُكْمِ لِأَخِيهِ."))
        self.assertEqual(c["example_evidence"], ["printed_source_example"] * 2)
