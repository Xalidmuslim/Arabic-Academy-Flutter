from tools.test_bayna_print88_20261212 import get,N
import unittest

class Printed89Test(unittest.TestCase):
    def test_recitation_disappearance_and_adjacency_preserve_printed_sources(self):
        recital = get("entries_level3_01_02.json", "l3u01_033")
        fade = get("entries_advanced_verbs_20261025.json", "l4independent_20261025_b_019")
        adjacent = get("entries_bayna_textbook_v3u14_20261207.json", "bayna_textbook_v3u14_024")
        for r in [recital, fade, adjacent]:
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (89, 93))
        self.assertEqual(recital["source_provenance"]["quran_references"], ["2:121", "91:1–2"])
        self.assertEqual(recital["example_evidence"], ["printed_source_example"] * 4 + ["editorial_example_i3rab_reviewed"])
        self.assertIn(N("الِاطْمِئْنَانِ"), fade["examples_ar"][1])
        self.assertEqual(adjacent["source_provenance"]["printed_illustration"], "adjacent_and_separate_houses")
        self.assertTrue(adjacent["book_references"])

    def test_right_avoid_meet_pupils_and_matted_keep_their_evidence(self):
        f = "entries_bayna_print89_20261212.json"
        avoid, meet, mat = [get(f, f"bayna_print89_20261212_{i:03d}") for i in [4, 5, 7]]
        pupils = get("entries_bayna_textbook_v2u05_20261210.json", "bayna_textbook_v2u05_021")
        for r in [avoid, meet, mat, pupils]:
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (89, 93))
        self.assertIn(N("مَوَاطِنَ السُّوءِ"), avoid["examples_ar"][1])
        self.assertTrue(meet["examples_ar"][0].endswith(N("بَعْدَ غِيَابِ عِشْرِينَ سَنَةً.")))
        self.assertEqual(pupils["source_provenance"]["cross_reference"], N("تِلْمِيذٌ"))
        self.assertEqual(pupils["example_evidence"], ["editorial_example_i3rab_reviewed"] * 2)
        self.assertTrue(pupils["book_references"])
        self.assertEqual(mat["example_evidence"], ["printed_source_example"] * 2)

    def test_right_ending_does_not_count_the_definition_continuation_as_a_word(self):
        f = "entries_bayna_print89_20261212.json"
        stumble, stammer = [get(f, f"bayna_print89_20261212_{i:03d}") for i in [8, 9]]
        tv = get("entries_level2_09_10.json", "l2u09_016")
        for r in [stumble, stammer, tv]:
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (89, 93))
        self.assertIn(N("عَنْ سَبَبِ وُجُودِهِ"), stumble["examples_ar"][0])
        self.assertIn(N("فَتَلَعْثَمَ فِي جَوَابِهِ"), stammer["examples_ar"][0])
        self.assertEqual(tv["source_provenance"]["printed_definition_continues_in"], "top_of_left_column_same_page")
        self.assertEqual(tv["source_provenance"]["printed_illustration"], "television_set")
        self.assertEqual(tv["example_evidence"], ["editorial_example_i3rab_reviewed", "printed_textbook_example"])
        self.assertEqual(tv["examples_ar"][-1], N("أُشَاهِدُ التِّلْفَازَ."))
        self.assertTrue(tv["book_references"])

    def test_left_opening_keeps_the_two_distinct_receiving_verbs_and_the_quran_boundary(self):
        f = "entries_bayna_print89_20261212.json"
        snatch = get(f, "bayna_print89_20261212_011")
        receive = get("entries_bayna_textbook_v4u08_20261211.json", "bayna_textbook_v4u08_023")
        that = get("entries_bayna_textbook_v1u12_20261209.json", "bayna_textbook_v1u12_007")
        delay = get(f, "bayna_print89_20261212_014")
        for r in [snatch, receive, that, delay]:
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (89, 93))
        self.assertEqual(snatch["example_evidence"], ["printed_source_example"] * 2)
        self.assertEqual(receive["source_provenance"]["cross_reference"], N("لَقِيَ"))
        self.assertEqual(receive["example_evidence"], ["printed_source_example"] * 2 + ["editorial_example_i3rab_reviewed"] * 3)
        self.assertEqual(that["source_provenance"]["quran_reference"], "2:253")
        self.assertEqual(that["examples_ar"][1], N("تِلْكَ الرُّسُلُ فَضَّلْنَا بَعْضَهُمْ عَلَى بَعْضٍ"))
        self.assertTrue(receive["book_references"] and that["book_references"])

    def test_left_ending_keeps_signature_illustrations_and_nominal_distinctions(self):
        f = "entries_bayna_print89_20261212.json"
        pupil, long, dirty, pollution, similar = [
            get(f, f"bayna_print89_20261212_{i:03d}") for i in [15, 16, 17, 18, 20]
        ]
        complete = get("entries_bayna_textbook_v2u12_20261210.json", "bayna_textbook_v2u12_019")
        for r in [pupil, long, dirty, pollution, similar, complete]:
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (89, 93))
        self.assertEqual(pupil["source_provenance"]["printed_illustration"], "pupil_writing_on_board")
        self.assertIn(N("مِنْ كُلِّ مَصْدَرٍ"), long["examples_ar"][0])
        self.assertEqual(dirty["source_provenance"]["printed_illustration"], "smoke_from_fire")
        self.assertEqual(dirty["example_evidence"], ["printed_source_example"] * 2)
        self.assertEqual(pollution["source_provenance"]["cross_reference"], N("لَوَّثَ"))
        self.assertEqual(pollution["example_evidence"], ["editorial_example_i3rab_reviewed"])
        self.assertTrue(complete["book_references"])
        self.assertIn(N("قَارَبَ الْمَرِيضُ الشِّفَاءَ"), similar["additional_meanings_ar"][0])
