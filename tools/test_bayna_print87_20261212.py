import json
from pathlib import Path
import unittest
from unicodedata import normalize

D = Path(__file__).resolve().parents[1] / "assets/data"

def N(text):
    return normalize("NFC", text)

def get(file, ident):
    return next(row for row in json.loads((D / file).read_text())["entries"] if row["id"] == ident)

class Printed87Test(unittest.TestCase):
    def test_right_opening_preserves_the_explicit_references_and_old_daily_id(self):
        offer = get("entries_daily_food_20261025.json", "editorial_daily_food_20261025_060")
        approach = get("entries_bayna_print87_20261212.json", "bayna_print87_20261212_002")
        decided = get("entries_bayna_print87_20261212.json", "bayna_print87_20261212_003")
        near = get("entries_bayna_print87_20261212.json", "bayna_print87_20261212_004")
        report = get("entries.json", "l1u15_009")
        for r in [offer, approach, decided, near, report]:
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (87, 91))
        self.assertEqual(offer["source_provenance"]["cross_reference"], N("قَدَّمَ"))
        self.assertEqual(near["source_provenance"]["cross_reference"], N("قَرَّبَ"))
        self.assertEqual(decided["example_evidence"], ["printed_source_example"] * 2)
        self.assertEqual(report["examples_ar"][0], N("كَتَبَ الطَّبِيبُ التَّقْرِيرَ الطِّبِّيَّ لِلْمَرِيضِ، وَكَتَبَ الْمُدِيرُ التَّقْرِيرَ النِّهَائِيَّ لِلشَّرِكَةِ."))
        self.assertIn(N("قَرَأَ الطَّبِيبُ التَّقْرِيرَ."), report["examples_ar"])
        self.assertTrue(report["book_references"])

    def test_runtime_corpus_includes_page_87(self):
        manifest = json.loads((D / "corpus_manifest.json").read_text())
        self.assertIn("assets/data/entries_bayna_print87_20261212.json", manifest["files"])

    def test_right_middle_distinguishes_the_quranic_form_from_the_dictionary_headword(self):
        divide = get("entries_bayna_textbook_v4u09_20261211.json", "bayna_textbook_v4u09_016")
        investigate = get("entries_bayna_print87_20261212.json", "bayna_print87_20261212_007")
        break_apart = get("entries_bayna_print87_20261212.json", "bayna_print87_20261212_008")
        turn = get("entries_verbs_nature_20261025.json", "editorial_verbs_nature_20261025_057")
        self.assertEqual(divide["source_provenance"]["cross_reference"], N("قَسَّمَ"))
        self.assertIn(N("تَقَصَّى جَمِيعَ جَوَانِبِ الْقَضِيَّةِ"), investigate["examples_ar"][0])
        self.assertEqual(break_apart["source_provenance"]["quran_example_scope"], "related_form_ii_not_headword")
        self.assertIn(N("وَتُقَطِّعُوا أَرْحَامَكُمْ"), break_apart["examples_ar"][1])
        self.assertEqual(turn["examples_ar"][1], N("يَتَقَلَّبُ الْمَرِيضُ كَثِيرًا عَلَى فِرَاشِهِ."))
        self.assertTrue(divide["book_references"])

    def test_right_ending_keeps_three_cross_references_and_two_printed_examples_each(self):
        shrink = get("entries_advanced_verbs_20261025.json", "l4independent_20261025_b_033")
        stir = get("entries_daily_food_20261025.json", "editorial_daily_food_20261025_024")
        imitate = get("entries_nouns_community_20261025.json", "ind_noun_community_20261026_089")
        prune = get("entries_editorial_agriculture_20261026.json", "editorial_agriculture_20261026_094")
        regress = get("entries_bayna_print87_20261212.json", "bayna_print87_20261212_014")
        for r in [shrink, stir, imitate, prune, regress]:
            self.assertEqual(r["source_provenance"]["printed_page"], 87)
        for r, ref in [(stir, "قَلَّبَ"), (imitate, "قَلَّدَ"), (prune, "قَلَّمَ")]:
            self.assertTrue(r["book_references"])
            self.assertEqual(r["source_provenance"]["cross_reference"], N(ref))
            self.assertNotIn("printed_source_example", r["example_evidence"])
        self.assertEqual(shrink["example_evidence"][:2], ["printed_source_example"] * 2)
        self.assertEqual(regress["examples_ar"][1], N("تَقَهْقَرَ اقْتِصَادُ الْبِلَادِ، بِسَبَبِ انْخِفَاضِ سِعْرِ الْعُمْلَةِ."))

    def test_left_opening_distinguishes_piety_from_the_similarly_spelled_verbs(self):
        piety = get("entries_level3_09_10.json", "l3u09_019")
        godfearing = get("entries_bayna_print87_20261212.json", "bayna_print87_20261212_016")
        vomit = get("entries_bayna_print87_20261212.json", "bayna_print87_20261212_017")
        vomiting = get("entries_bayna_print87_20261212.json", "bayna_print87_20261212_018")
        self.assertEqual(piety["examples_ar"][1], N("وَتَزَوَّدُوا فَإِنَّ خَيْرَ الزَّادِ التَّقْوَى"))
        self.assertTrue(piety["book_references"])
        self.assertEqual(godfearing["examples_ar"][0], N("تِلْكَ الْجَنَّةُ الَّتِي نُورِثُ مِنْ عِبَادِنَا مَنْ كَانَ تَقِيًّا"))
        self.assertEqual(vomit["source_provenance"]["see_also"], N("قَاءَ"))
        self.assertEqual(vomiting["source_provenance"]["cross_reference"], N("تَقَيَّأَ"))
        self.assertEqual(vomiting["example_evidence"], ["editorial_example_i3rab_reviewed"])

    def test_left_middle_and_ending_keep_distinct_senses_forms_and_textbook_ids(self):
        reproduction = get("entries_nouns_environment_20261025.json", "ind_noun_environment_20261026_096")
        increase = get("entries_advanced_verbs_20261025.json", "l4independent_20261025_b_022")
        idle = get("entries_bayna_print87_20261212.json", "bayna_print87_20261212_021")
        equal = get("entries_bayna_print87_20261212.json", "bayna_print87_20261212_022")
        support = get("entries_bayna_print87_20261212.json", "bayna_print87_20261212_023")
        solidarity = get("entries_level4_draft_01_02.json", "l4draft02_007")
        eager = get("entries_bayna_print87_20261212.json", "bayna_print87_20261212_025")
        for r in [reproduction, increase, idle, equal, support, solidarity, eager]:
            self.assertEqual(r["source_provenance"]["printed_page"], 87)
        self.assertEqual(reproduction["source_provenance"]["cross_reference"], N("تَكَاثَرَ"))
        self.assertTrue(reproduction["book_references"])
        self.assertEqual(increase["examples_ar"][2], N("أَلْهَاكُمُ التَّكَاثُرُ"))
        self.assertEqual(increase["source_provenance"]["quran_example_scope"], "printed_example_uses_verbal_noun")
        self.assertEqual(equal["examples_ar"][1], N("يَجِبُ أَنْ تَتَكَافَأَ الْفُرَصُ لِجَمِيعِ الْمُوَاطِنِينَ."))
        self.assertEqual(support["example_evidence"], ["printed_source_example"] * 2)
        self.assertEqual(solidarity["examples_ar"][0], N("الْمُجْتَمَعُ الْإِسْلَامِيُّ مَعْرُوفٌ بِالتَّكَافُلِ بَيْنَ أَبْنَائِهِ."))
        self.assertTrue(solidarity["book_references"])
