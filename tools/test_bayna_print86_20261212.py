import json
from pathlib import Path
import unittest
from unicodedata import normalize

D = Path(__file__).resolve().parents[1] / "assets/data"

def N(text):
    return normalize("NFC", text)

def get(file, ident):
    return next(row for row in json.loads((D / file).read_text())["entries"] if row["id"] == ident)

class Printed86Test(unittest.TestCase):
    def test_right_opening_keeps_two_quran_boundaries_and_retains_textbook_ids(self):
        examine = get("entries_bayna_print86_20261212.json", "bayna_print86_20261212_001")
        understand = get("entries_bayna_print86_20261212.json", "bayna_print86_20261212_002")
        ponder = get("entries_bayna_textbook_v4u03_20261211.json", "bayna_textbook_v4u03_014")
        come_apart = get("entries_bayna_textbook_v2u06_20261210.json", "bayna_textbook_v2u06_020")
        for r in [examine, understand, ponder, come_apart]:
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (86, 90))
        self.assertEqual(examine["examples_ar"][1], N("وَتَفَقَّدَ الطَّيْرَ فَقَالَ مَا لِيَ لَا أَرَى الْهُدْهُدَ"))
        self.assertEqual(ponder["examples_ar"][1], N("وَيَتَفَكَّرُونَ فِي خَلْقِ السَّمَاوَاتِ وَالْأَرْضِ"))
        self.assertEqual(examine["source_provenance"]["quran_reference"], "27:20")
        self.assertEqual(ponder["source_provenance"]["quran_reference"], "3:191")
        self.assertEqual(come_apart["source_provenance"]["printed_illustration"], "disassembled_car")
        self.assertTrue(ponder["book_references"])
        self.assertTrue(come_apart["book_references"])

    def test_runtime_corpus_includes_page_86(self):
        manifest = json.loads((D / "corpus_manifest.json").read_text())
        self.assertIn("assets/data/entries_bayna_print86_20261212.json", manifest["files"])

    def test_right_middle_does_not_confuse_thinking_understanding_and_excelling(self):
        thought = get("entries_level3_15_16.json", "l3u16_009")
        understand = get("entries_bayna_print86_20261212.json", "bayna_print86_20261212_006")
        excel = get("entries_level2_07_08.json", "l2u08_023")
        meet = get("entries_bayna_print86_20261212.json", "bayna_print86_20261212_008")
        self.assertEqual(thought["source_provenance"]["cross_reference"], N("فَكَّرَ"))
        self.assertEqual(thought["example_evidence"], ["editorial_example_i3rab_reviewed"])
        self.assertEqual(understand["examples_ar"][0], N("تَفَهَّمْتُ سَبَبَ سَفَرِهِ."))
        self.assertEqual(excel["examples_ar"][0], N("تَفَوَّقَ أَحْمَدُ فِي اخْتِبَارِ الرِّيَاضِيَّاتِ."))
        self.assertEqual(meet["examples_ar"][0], N("تَقَابَلَ الصَّدِيقَانِ بَعْدَ طُولِ فِرَاقٍ."))
        self.assertTrue(thought["book_references"])
        self.assertTrue(excel["book_references"])

    def test_right_ending_keeps_all_five_headwords_and_the_exact_verse_boundaries(self):
        fight = get("entries_bayna_textbook_v2u09_20261210.json", "bayna_textbook_v2u09_015")
        age = get("entries_bayna_print86_20261212.json", "bayna_print86_20261212_010")
        converge = get("entries_bayna_print86_20261212.json", "bayna_print86_20261212_011")
        reports = get("entries_bayna_print86_20261212.json", "bayna_print86_20261212_012")
        share = get("entries_verbs_social_20261025.json", "editorial_verbs_social_20261025_028")
        for r in [fight, age, converge, reports, share]:
            self.assertEqual(r["source_provenance"]["printed_page"], 86)
        self.assertEqual(fight["examples_ar"][1], N("وَإِنْ طَائِفَتَانِ مِنَ الْمُؤْمِنِينَ اقْتَتَلُوا فَأَصْلِحُوا بَيْنَهُمَا"))
        self.assertEqual(share["examples_ar"][2], N("تَقَاسَمُوا بِاللَّهِ لَنُبَيِّتَنَّهُ وَأَهْلَهُ"))
        self.assertEqual(share["source_provenance"]["quran_reference"], "27:49")
        self.assertEqual(reports["source_provenance"]["cross_reference"], N("تَقْرِيرٌ"))
        self.assertEqual(reports["example_evidence"], ["editorial_example_i3rab_reviewed"])
        self.assertTrue(fight["book_references"])

    def test_left_opening_distinguishes_the_textbook_sense_and_preserves_illustrations(self):
        both = get("entries_bayna_textbook_v4u11_20261211.json", "bayna_textbook_v4u11_014")
        drip = get("entries_bayna_print86_20261212.json", "bayna_print86_20261212_015")
        cross = get("entries_bayna_print86_20261212.json", "bayna_print86_20261212_016")
        retire = get("entries_bayna_print86_20261212.json", "bayna_print86_20261212_017")
        self.assertIn(N("تَدَافَعَ النَّاسُ وَتَزَاحَمُوا عَلَى شَيْءٍ أَوْ عِنْدَهُ."), both["additional_meanings_ar"])
        self.assertEqual(both["book_references"][0]["printed_lesson_page"], 279)
        self.assertEqual(drip["source_provenance"]["printed_illustration"], "falling_drops")
        self.assertEqual(cross["source_provenance"]["printed_illustration"], "intersecting_lines")
        self.assertEqual(retire["examples_ar"][0], N("يَتَقَاعَدُ الْمُوَظَّفُونَ عِنْدَ بُلُوغِ السِّتِّينَ."))

    def test_left_ending_keeps_old_ids_and_exact_ayah_boundaries_and_declension(self):
        slack = get("entries_bayna_print86_20261212.json", "bayna_print86_20261212_018")
        craft = get("entries_bayna_textbook_v4u09_20261211.json", "bayna_textbook_v4u09_014")
        accept = get("entries_bayna_print86_20261212.json", "bayna_print86_20261212_020")
        advance = get("entries_verbs_learning_20261025.json", "editorial_verbs_learning_20261025_085")
        estimate = get("entries_level2_07_08.json", "l2u08_012")
        for r in [slack, craft, accept, advance, estimate]:
            self.assertEqual(r["source_provenance"]["printed_page"], 86)
        self.assertEqual(accept["examples_ar"][2], N("رَبَّنَا تَقَبَّلْ مِنَّا إِنَّكَ أَنْتَ السَّمِيعُ الْعَلِيمُ"))
        self.assertEqual(advance["examples_ar"][1], N("لِمَنْ شَاءَ مِنْكُمْ أَنْ يَتَقَدَّمَ أَوْ يَتَأَخَّرَ"))
        self.assertEqual(advance["examples_ar"][2], N("تَقَدَّمَ بِشَكْوَى إِلَى الْقَاضِي."))
        self.assertEqual(estimate["source_provenance"]["cross_reference"], N("قَدَّرَ"))
        self.assertNotIn("printed_source_example", estimate["example_evidence"])
        for r in [craft, advance, estimate]:
            self.assertTrue(r["book_references"])
