import json
from pathlib import Path
import unittest
from unicodedata import normalize

D = Path(__file__).resolve().parents[1] / "assets/data"

def N(text):
    return normalize("NFC", text)

def get(file, ident):
    return next(row for row in json.loads((D / file).read_text())["entries"] if row["id"] == ident)

class Printed88Test(unittest.TestCase):
    def test_right_opening_preserves_the_printed_boundary_and_open_textbook_link(self):
        complement = get("entries_bayna_print88_20261212.json", "bayna_print88_20261212_001")
        endure = get("entries_bayna_print88_20261212.json", "bayna_print88_20261212_002")
        arrogant = get("entries_bayna_print88_20261212.json", "bayna_print88_20261212_003")
        enlarge = get("entries_advanced_astronomy_20261025.json", "editorial_astronomy_20261025_032")
        for r in [complement, endure, arrogant, enlarge]:
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (88, 92))
        self.assertEqual(complement["example_evidence"], ["printed_source_example"] * 2)
        self.assertEqual(endure["example_evidence"], ["printed_source_example"] * 2)
        self.assertEqual(arrogant["examples_ar"][0], N("سَأَصْرِفُ عَنْ آيَاتِيَ الَّذِينَ يَتَكَبَّرُونَ فِي الْأَرْضِ بِغَيْرِ الْحَقِّ"))
        self.assertEqual(arrogant["source_provenance"]["quran_reference"], "7:146")
        self.assertEqual(enlarge["source_provenance"]["cross_reference"], N("كَبَّرَ"))
        self.assertTrue(enlarge["book_references"])
        self.assertNotIn("printed_lesson_page", enlarge["book_references"][0])
        self.assertNotIn("printed_source_example", enlarge["example_evidence"])

    def test_runtime_corpus_includes_page_88(self):
        manifest = json.loads((D / "corpus_manifest.json").read_text())
        self.assertIn("assets/data/entries_bayna_print88_20261212.json", manifest["files"])

    def test_right_middle_distinguishes_grouping_concealment_turbidity_and_piling(self):
        group = get("entries_bayna_print88_20261212.json", "bayna_print88_20261212_005")
        conceal = get("entries_bayna_print88_20261212.json", "bayna_print88_20261212_006")
        turbid = get("entries_bayna_print88_20261212.json", "bayna_print88_20261212_007")
        noun = get("entries_bayna_print88_20261212.json", "bayna_print88_20261212_008")
        verb = get("entries_bayna_print88_20261212.json", "bayna_print88_20261212_009")
        for r in [group, conceal, turbid, noun, verb]:
            self.assertEqual(r["source_provenance"]["printed_page"], 88)
        self.assertIn(N("عَلَى أَخْبَارِ الْهَزِيمَةِ"), conceal["examples_ar"][0])
        self.assertEqual(turbid["source_provenance"]["printed_illustration"], "clear_and_turbid_water")
        self.assertEqual(noun["source_provenance"]["cross_reference"], N("تَكَدَّسَ"))
        self.assertEqual(noun["example_evidence"], ["editorial_example_i3rab_reviewed"])
        self.assertEqual(verb["examples_ar"][1], N("تَكَدَّسَ الْمَالُ فِي خَزَائِنِهِ."))
        self.assertEqual(verb["example_evidence"], ["printed_source_example"] * 2)

    def test_right_ending_keeps_repetition_courtesy_honor_and_earning_distinct(self):
        repeat = get("entries_bayna_textbook_v2u10_20261210.json", "bayna_textbook_v2u10_014")
        courtesy = get("entries_bayna_print88_20261212.json", "bayna_print88_20261212_011")
        honor = get("entries_level2_07_08.json", "l2u08_013")
        earn = get("entries_bayna_print88_20261212.json", "bayna_print88_20261212_013")
        for r in [repeat, courtesy, honor, earn]:
            self.assertEqual(r["source_provenance"]["printed_page"], 88)
        self.assertEqual(repeat["example_evidence"][:2], ["printed_source_example"] * 2)
        self.assertTrue(repeat["book_references"])
        self.assertEqual(courtesy["example_evidence"], ["printed_source_example"] * 3)
        self.assertEqual(honor["source_provenance"]["cross_reference"], N("كَرَّمَ"))
        self.assertTrue(honor["book_references"])
        self.assertEqual(honor["example_evidence"], ["editorial_example_i3rab_reviewed"])
        self.assertEqual(earn["examples_ar"][1], N("كَانَ الشُّعَرَاءُ يَتَكَسَّبُونَ مِنَ الشِّعْرِ."))

    def test_left_opening_keeps_the_illustration_two_pledge_examples_and_roots_apart(self):
        break_apart = get("entries_bayna_print88_20261212.json", "bayna_print88_20261212_014")
        uncover = get("entries_bayna_print88_20261212.json", "bayna_print88_20261212_015")
        pledge = get("entries_bayna_textbook_v2u11_20261210.json", "bayna_textbook_v2u11_019")
        shroud = get("entries_bayna_textbook_v3u03_20261210.json", "bayna_textbook_v3u03_018")
        for r in [break_apart, uncover, pledge, shroud]:
            self.assertEqual(r["source_provenance"]["printed_page"], 88)
        self.assertEqual(break_apart["source_provenance"]["printed_illustration"], "broken_glassware")
        self.assertEqual(uncover["examples_ar"][0], N("لَمْ تَتَكَشَّفْ أَسْبَابُ اسْتِقَالَةِ الرَّئِيسِ بَعْدُ."))
        self.assertEqual(pledge["example_evidence"][:2], ["printed_source_example"] * 2)
        self.assertTrue(pledge["book_references"])
        self.assertEqual(shroud["source_provenance"]["cross_reference"], N("كَفَّنَ"))
        self.assertTrue(shroud["book_references"])

    def test_left_cost_and_commission_are_separate_printed_positions(self):
        cost = get("entries_level4_draft_03_04.json", "l4draft04_011")
        assume = get("entries_practical_crafts_20261025.json", "editorial_crafts_20261025_066")
        succeed = get("entries_bayna_print88_20261212.json", "bayna_print88_20261212_020")
        speak = get("entries.json", "l1u10_030")
        assignment = get("entries_nouns_time_planning_20261026.json", "editorial_time_20261026_112")
        for r in [cost, assume, succeed, speak, assignment]:
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (88, 92))
        self.assertEqual(assignment["source_provenance"]["printed_column_positions"], [9, 10])
        self.assertEqual(assignment["example_evidence"], ["printed_source_example"] * 3 + ["editorial_example_i3rab_reviewed"])
        self.assertEqual(cost["example_evidence"][:2], ["printed_source_example"] * 2)
        self.assertTrue(speak["book_references"])
        self.assertEqual(assume["examples_ar"][0], N("تَكَلَّفَ الرَّجُلُ نَفَقَاتِ الدَّعْوَةِ مَعَ أَنَّهُ فَقِيرٌ."))

    def test_left_ending_keeps_cross_reference_and_the_printed_continuation(self):
        kinya = get("entries_bayna_textbook_v3u09_20261210.json", "bayna_textbook_v3u09_019")
        wires = get("entries_bayna_print88_20261212.json", "bayna_print88_20261212_025")
        conjecture = get("entries_bayna_print88_20261212.json", "bayna_print88_20261212_026")
        snow = get("entries_bayna_print88_20261212.json", "bayna_print88_20261212_027")
        parts = get("entries_verbs_nature_20261025.json", "editorial_verbs_nature_20261025_059")
        shine = get("entries_verbs_nature_20261025.json", "editorial_verbs_nature_20261025_043")
        for r in [kinya, wires, conjecture, snow, parts, shine]:
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (88, 92))
        self.assertEqual(kinya["source_provenance"]["cross_reference"], N("كَنَّى"))
        self.assertTrue(kinya["book_references"])
        self.assertTrue(all(x == "editorial_example_i3rab_reviewed" for x in kinya["example_evidence"]))
        self.assertIn(N("فَالْغَيْبُ لَا يَعْلَمُهُ إِلَّا اللَّهُ"), conjecture["examples_ar"][0])
        self.assertIn(N("مِنْ ثَلَاثِينَ جُزْءًا"), parts["examples_ar"][0])
        self.assertEqual(shine["source_provenance"]["printed_examples_pages"][1], {"printed_page": 89, "pdf_page": 93})
        self.assertEqual(shine["source_provenance"]["printed_illustration"], "pearl_in_shell")
        self.assertIn(N("بِنَجَاحِ ابْنِهَا"), shine["examples_ar"][1])
