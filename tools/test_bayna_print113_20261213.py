import unittest
from tools.test_bayna_print88_20261212 import N, get

PAGE = "entries_bayna_print113_20261213.json"

class Printed113Test(unittest.TestCase):
    def test_fixed_praise_formula_and_lexical_verb_remain_distinct(self):
        printed = get(PAGE, "bayna_print113_20261213_001")
        earlier = get("entries_bayna_print112_20261213.json", "bayna_print112_20261213_021")
        self.assertEqual(N(printed["arabic"]), N("حَبَّذَا"))
        self.assertEqual(N(earlier["arabic"]), N("حَبَّذَ"))
        self.assertEqual(printed["source_provenance"]["printed_page"], 113)
        self.assertEqual(printed["source_provenance"]["pdf_page"], 117)

    def test_particle_uses_govern_two_different_constructions(self):
        row = get("entries_bayna_textbook_v4u03_20261211.json", "bayna_textbook_v4u03_018")
        self.assertEqual(row["source_provenance"]["quran_reference"], "2:187")
        self.assertIn(N("حَتَّى اللَّيْلِ"), row["examples_ar"][0])
        self.assertIn(N("يَتَبَيَّنَ"), row["examples_ar"][2])
        self.assertIn(N("أَنْ"), row["grammar"][0])

    def test_stone_and_legal_verb_are_distinct(self):
        noun = get("entries_bayna_textbook_v4u16_20261212.json", "bayna_textbook_v4u16_021")
        verb = get(PAGE, "bayna_print113_20261213_021")
        self.assertEqual(N(noun["arabic"]), N("حَجَرٌ"))
        self.assertEqual(N(verb["arabic"]), N("حَجَرَ"))
        self.assertEqual(noun["source_provenance"]["quran_reference"], "2:60")
        self.assertIn(N("عَلَى"), verb["grammar"][0])

    def test_geographical_name_preserves_print_without_guessing_an_ending(self):
        row = get(PAGE, "bayna_print113_20261213_017")
        self.assertEqual(N(row["arabic"]), N("الْحِجَازُ"))
        self.assertEqual(row["source_provenance"]["printed_headword"], N("حِجَاز"))
        self.assertEqual(row["source_provenance"]["printed_page"], 113)
