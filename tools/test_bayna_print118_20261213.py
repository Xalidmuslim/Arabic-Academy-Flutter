import unittest
from tools.test_bayna_print88_20261212 import N, get

PAGE = "entries_bayna_print118_20261213.json"

class Printed118Test(unittest.TestCase):
    def test_horse_is_not_the_feminine_adjective(self):
        horse = get("entries_level3_09_10.json", "l3u10_012")
        chaste = get(PAGE, "bayna_print118_20261213_016")
        self.assertEqual(N(horse["arabic"]), N("حِصَانٌ"))
        self.assertEqual(N(chaste["arabic"]), N("حَصَانٌ"))
        self.assertEqual(chaste["source_provenance"]["printed_page"], 118)

    def test_scanned_insect_illustration_is_not_a_taxonomic_equivalence(self):
        insect = get("entries_nouns_environment_20261025.json", "ind_noun_environment_20261026_118")
        self.assertEqual((insect["source_provenance"]["printed_page"], insect["source_provenance"]["pdf_page"]), (118, 122))
        self.assertIn(N("مِنَ الْعَنْكَبِيَّاتِ، لَا مِنَ الْحَشَرَاتِ"), insect["usage_note_ar"])

    def test_siege_keeps_print_and_modern_dictionary_forms_separate(self):
        item = get(PAGE, "bayna_print118_20261213_014")
        self.assertEqual(N(item["source_provenance"]["cross_reference"]), N("حَصَرَ"))
        self.assertIn(N("لِـ«حَاصَرَ»"), " ".join(item["grammar"]))
