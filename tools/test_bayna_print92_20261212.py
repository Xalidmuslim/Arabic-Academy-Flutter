from tools.test_bayna_print88_20261212 import get,N
import json
from pathlib import Path
import unittest

class Printed92Test(unittest.TestCase):
    def test_right_opening_counts_three_headwords_and_preserves_the_verse(self):
        f = "entries_bayna_print92_20261212.json"
        birth, forget, compete = [get(f, f"bayna_print92_20261212_{i:03d}") for i in [1,2,3]]
        for r in [birth, forget, compete]:
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (92, 96))
        self.assertIn(N("لِاسْتِمْرَارِ حَيَاةِ الْإِنْسَانِ"), birth["examples_ar"][0])
        self.assertIn(N("لَمْ يَنْسَ الْمَوْضُوعَ"), forget["examples_ar"][0])
        self.assertEqual(compete["source_provenance"]["quran_reference"], "83:26")
        self.assertEqual(compete["examples_ar"][1], N("وَفِي ذَلِكَ فَلْيَتَنَافَسِ الْمُتَنَافِسُونَ"))
        self.assertIn("assets/data/" + f, json.loads(Path("assets/data/corpus_manifest.json").read_text())["files"])

    def test_right_middle_distinguishes_the_two_contradiction_headings(self):
        f = "entries_bayna_print92_20261212.json"
        noun = get("entries_level3_01_02.json", "l3u01_030")
        verb = get("entries_advanced_verbs_20261025.json", "l4independent_20261025_b_029")
        transmit, reach = [get(f, f"bayna_print92_20261212_{i:03d}") for i in [6,7]]
        for r in [noun, verb, transmit, reach]:
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (92, 96))
        self.assertEqual(noun["source_provenance"]["cross_reference"], N("تَنَاقَضَ"))
        self.assertTrue(noun["book_references"])
        self.assertIn(N("مَعَ أَفْعَالِهِ"), verb["examples_ar"][0])
        self.assertEqual(reach["source_provenance"]["quran_reference"], "5:79")
        self.assertEqual(reach["examples_ar"][1], N("كَانُوا لَا يَتَنَاهَوْنَ عَنْ مُنْكَرٍ فَعَلُوهُ"))

    def test_right_ending_keeps_illustration_and_cross_column_boundary(self):
        f = "entries_bayna_print92_20261212.json"
        clash, feign, forecast, alert = [get(f, f"bayna_print92_20261212_{i:03d}") for i in [8,10,11,12]]
        receive = get("entries.json", "l1u4_020")
        for r in [clash, feign, forecast, alert, receive]:
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (92, 96))
        self.assertIn(N("الْمُتَقَاتِلُونَ يَتَنَاوَشُونَ"), clash["examples_ar"][0])
        self.assertEqual(receive["source_provenance"]["printed_illustration"], "child_eating")
        self.assertTrue(receive["book_references"])
        self.assertIn(N("بِأَحْوَالِ الْجَوِّ"), forecast["examples_ar"][1])
        self.assertIn(N("بَعْدَ وَقْتٍ طَوِيلٍ"), alert["examples_ar"][1])
        self.assertEqual(alert["source_provenance"]["printed_examples_span"], "right_column_end_and_left_column_top_same_page")

    def test_left_opening_tracks_that_same_verse_occurs_twice(self):
        f = "entries_bayna_print92_20261212.json"
        resign, descend = [get(f, f"bayna_print92_20261212_{i:03d}") for i in [13,14]]
        walk = get("entries.json", "l2u02_032")
        revelation = get("entries_level3_01_02.json", "l3u01_006")
        for r in [resign, descend, walk, revelation]:
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (92, 96))
        self.assertIn(N("عَنْ مَنْصِبِهِ"), resign["examples_ar"][0])
        self.assertEqual(descend["source_provenance"]["quran_reference"], "97:4")
        self.assertEqual(walk["example_evidence"], ["printed_source_example"] * 3 + ["editorial_example_i3rab_reviewed"])
        self.assertEqual(revelation["source_provenance"]["quran_references"], ["56:80", "69:43"])
        self.assertEqual(revelation["examples_ar"][1], N("تَنْزِيلٌ مِنْ رَبِّ الْعَالَمِينَ"))
        self.assertTrue(walk["book_references"] and revelation["book_references"])

    def test_left_middle_distinguishes_cross_references_from_printed_examples(self):
        f = "entries_bayna_print92_20261212.json"
        raise_child = get("entries_level3_13_14.json", "l3u13_007")
        theorize, clean = [get(f, f"bayna_print92_20261212_{i:03d}") for i in [18,19]]
        organize = get("entries_bayna_textbook_v3u06_20261210.json", "bayna_textbook_v3u06_019")
        for r in [raise_child, theorize, clean, organize]:
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (92, 96))
        self.assertEqual(raise_child["source_provenance"]["cross_reference"], N("نَشَّأَ"))
        self.assertEqual(raise_child["example_evidence"], ["editorial_example_i3rab_reviewed"])
        self.assertIn(N("لَا يُمْكِنُ تَطْبِيقُهُ"), theorize["examples_ar"][0])
        self.assertEqual(clean["source_provenance"]["cross_reference"], N("نَظَّفَ"))
        self.assertEqual(organize["source_provenance"]["cross_reference"], N("نَظَّمَ"))
        self.assertTrue(organize["book_references"])

    def test_left_closing_keeps_breathing_witnesses_and_actual_cross_references(self):
        f = "entries_bayna_print92_20261212.json"
        mar, explore = [get(f, f"bayna_print92_20261212_{i:03d}") for i in [21,24]]
        breathe = get("entries_verbs_home_20261025.json", "editorial_verbs_home_20261025_025")
        implement = get("entries_level4_draft_05_06.json", "l4draft06_021")
        for r in [mar, breathe, implement, explore]:
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (92, 96))
        self.assertEqual(mar["source_provenance"]["cross_reference"], N("نَغَّصَ"))
        self.assertEqual(breathe["source_provenance"]["quran_reference"], "81:18")
        self.assertEqual(breathe["examples_ar"][2], N("وَالصُّبْحِ إِذَا تَنَفَّسَ"))
        self.assertEqual(breathe["source_provenance"]["printed_illustration"], "inhalation_and_exhalation_diagram")
        self.assertEqual(implement["source_provenance"]["cross_reference"], N("نَفَّذَ"))
        self.assertTrue(breathe["book_references"] and implement["book_references"])
        self.assertEqual(explore["source_provenance"]["cross_reference"], N("نَقَّبَ"))
