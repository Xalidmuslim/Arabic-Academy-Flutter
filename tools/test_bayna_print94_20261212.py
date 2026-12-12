import json
from pathlib import Path
import unittest

from tools.test_bayna_print88_20261212 import N, get

class Printed94Test(unittest.TestCase):
    def test_right_opening_preserves_the_printed_boundary_and_textbook_link(self):
        f = "entries_bayna_print94_20261212.json"
        eager, tense = [get(f, f"bayna_print94_20261212_{i:03d}") for i in (1,4)]
        dally = get("entries_bayna_textbook_v3u06_20261210.json", "bayna_textbook_v3u06_020")
        repent = get("entries_level2_11_12.json", "l2u11_020")
        for r in (eager, dally, repent, tense):
            p = r["source_provenance"]
            self.assertEqual((p["printed_page"], p["pdf_page"]), (94, 98))
        self.assertEqual(eager["source_provenance"]["printed_feminine"], N("تَوَّاقَةٌ"))
        self.assertEqual(dally["book_references"][0]["printed_glossary_position"], 20)
        self.assertEqual(repent["source_provenance"]["quran_reference"], "66:8")
        self.assertTrue(repent["examples_ar"][0].endswith(N("تَوْبَةً نَصُوحًا")))
        self.assertEqual(tense["example_evidence"], ["printed_source_example"] * 2)
        self.assertIn("assets/data/" + f, json.loads(Path("assets/data/corpus_manifest.json").read_text())["files"])

    def test_right_5_to_8_keep_cross_reference_ayah_and_old_ids(self):
        tense = get("entries_level3_11_12.json", "l3u12_016")
        ache = get("entries_bayna_print94_20261212.json", "bayna_print94_20261212_006")
        turn = get("entries_bayna_textbook_v2u14_20261210.json", "bayna_textbook_v2u14_017")
        instructions = get("entries_level2_11_12.json", "l2u12_024")
        for r in (tense, ache, turn, instructions):
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (94, 98))
        self.assertEqual(tense["source_provenance"]["cross_reference"], N("تَوَتَّرَ"))
        self.assertNotIn("printed_source_example", tense["example_evidence"])
        self.assertEqual(len(tense["book_references"]), 2)
        self.assertEqual(turn["source_provenance"]["quran_reference"], "28:22")
        self.assertTrue(turn["examples_ar"][1].endswith(N("سَوَاءَ السَّبِيلِ")))
        self.assertEqual(turn["book_references"][0]["printed_glossary_position"], 17)
        self.assertEqual(instructions["source_provenance"]["printed_plural"], N("تَوْجِيهَاتٌ"))

    def test_right_closing_distinguishes_religious_and_generic_senses(self):
        unity = get("entries_level2_11_12.json", "l2u11_003")
        intend = get("entries_advanced_verbs_20261025.json", "l4independent_20261025_b_031")
        for r in (unity, intend):
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (94, 98))
        self.assertIn(N("أَسْمَائِهِ وَصِفَاتِهِ"), unity["meaning_ar"])
        self.assertEqual(unity["source_provenance"]["cross_reference"], N("وَحَّدَ"))
        self.assertEqual(len(unity["book_references"]), 2)
        self.assertEqual(intend["example_evidence"], ["printed_source_example", "editorial_example_i3rab_reviewed"])
        self.assertIn(N("عَبْرَ الْغَابَةِ"), intend["examples_ar"][0])

    def test_left_opening_limits_ayah_and_keeps_distribution_study_link(self):
        f = "entries_bayna_print94_20261212.json"
        torah, mediate, ask = [get(f, f"bayna_print94_20261212_{i:03d}") for i in (11,13,14)]
        distribute = get("entries_nouns_commerce_20261025.json", "ind_noun_commerce_20261026_116")
        for r in (torah, distribute, mediate, ask):
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (94, 98))
        self.assertEqual(torah["source_provenance"]["quran_reference"], "3:3")
        self.assertTrue(torah["examples_ar"][0].endswith(N("وَأَنْزَلَ التَّوْرَاةَ وَالْإِنْجِيلَ")))
        self.assertEqual(distribute["source_provenance"]["cross_reference"], N("وَزَّعَ"))
        self.assertEqual(distribute["book_references"][0]["printed_glossary_position"], 19)
        self.assertNotIn("printed_source_example", distribute["example_evidence"])
        self.assertEqual(mediate["example_evidence"], ["printed_source_example"] * 3)
        self.assertIn(N("لِيَعْفُوَ عَنْهُ"), ask["examples_ar"][0])

    def test_left_middle_keeps_stable_ablution_entry_and_the_different_roots(self):
        f = "entries_bayna_print94_20261212.json"
        preface, cement, ill = [get(f, f"bayna_print94_20261212_{i:03d}") for i in (16,17,18)]
        ablution = get("entries.json", "l1u2_034")
        for r in (ablution, preface, cement, ill):
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (94, 98))
        self.assertEqual(ablution["book_references"][0]["printed_glossary_position"], 12)
        self.assertIn(N("الْوَضُوءُ"), ablution["usage_note_ar"])
        self.assertIn(N("تَعْرِفْ"), preface["examples_ar"][0])
        self.assertIn(N("بَعْضِهِمْ"), cement["examples_ar"][0])
        self.assertEqual(ill["examples_ar"], [N("تَوَعَّكَ السَّائِقُ بَعْدَ الْحَادِثِ.")])

    def test_left_closing_keeps_the_continued_examples_on_the_printed_headword(self):
        deeper = get("entries_bayna_print94_20261212.json", "bayna_print94_20261212_019")
        available = get("entries_bayna_textbook_v2u14_20261210.json", "bayna_textbook_v2u14_018")
        for r in (deeper, available):
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (94, 98))
        self.assertEqual(available["source_provenance"]["printed_example_continuation_page"], 95)
        self.assertEqual(available["source_provenance"]["pdf_example_continuation_page"], 99)
        self.assertEqual(available["example_evidence"], ["printed_source_example"] * 2 + ["editorial_example_i3rab_reviewed"] * 2)
        self.assertIn(N("لَدَيَّ بَعْضُ الْأَمْوَالِ"), available["examples_ar"][1])
        self.assertEqual(available["book_references"][0]["printed_lesson_page"], 363)
