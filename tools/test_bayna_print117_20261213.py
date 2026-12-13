import unittest
from tools.test_bayna_print88_20261212 import N, get

PAGE = "entries_bayna_print117_20261213.json"

class Printed117Test(unittest.TestCase):
    def test_three_vocalizations_are_separate_lemmas(self):
        assume = get(PAGE, "bayna_print117_20261213_008")
        count = get("entries.json", "l2u06_030")
        lineage = get(PAGE, "bayna_print117_20261213_011")
        self.assertEqual(N(assume["arabic"]), N("حَسِبَ"))
        self.assertEqual(N(count["arabic"]), N("حَسَبَ"))
        self.assertEqual(N(lineage["arabic"]), N("حَسُبَ"))
        self.assertEqual(count["source_provenance"]["printed_page"], 117)

    def test_sufficiency_and_lineage_are_not_cross_attributed(self):
        suffices = get(PAGE, "bayna_print117_20261213_010")
        lineage = get("entries_bayna_textbook_v2u03_20261210.json", "bayna_textbook_v2u03_018")
        self.assertEqual(N(suffices["arabic"]), N("حَسْبُ"))
        self.assertEqual(N(suffices["source_provenance"]["printed_headword"]), N("حَسْب"))
        self.assertEqual(N(lineage["arabic"]), N("حَسَبٌ"))
        self.assertEqual(suffices["source_provenance"]["quran_reference"], "8:64")
        self.assertNotEqual(lineage["source_provenance"].get("quran_reference"), "8:64")

    def test_account_keeps_both_columns_in_the_same_article(self):
        row = get("entries_semantic_disambiguation_20261025.json", "semantic_polysemy_20261025_053")
        self.assertEqual((row["source_provenance"]["printed_page"], row["source_provenance"]["pdf_page"]), (117, 121))
        senses = " ".join(row["additional_meanings_ar"])
        for word in ("حِسَابًا", "الْمَصْرِفِ", "تَضْيِيقٍ", "التَّكَالِيفُ"):
            self.assertIn(N(word), senses)
