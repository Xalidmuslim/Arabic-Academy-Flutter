import unittest
from tools.test_bayna_print88_20261212 import N, get

class Printed109Test(unittest.TestCase):
    def test_partial_guava_witness_does_not_certify_print_vowel(self):
        item = get("entries_bayna_print109_20261213.json", "bayna_print109_20261213_001")
        self.assertEqual(N(item["arabic"]), N("جُوَافَةٌ"))
        self.assertEqual(item["source_provenance"]["printed_headword"], "جوافة")
        self.assertEqual(item["visual_verification"]["status"], "printed_letters_confirmed_initial_vowel_unresolved")

    def test_scout_and_generation_senses(self):
        scouts = get("entries_bayna_textbook_v1u16_20261209.json", "bayna_textbook_v1u16_012")
        self.assertEqual(scouts["source_provenance"]["printed_page"], 109)
        self.assertIn(N("جَوَّالٍ"), scouts["additional_meanings_ar"][0])
        hunger = get("entries_level3_09_10.json", "l3u10_021")
        self.assertEqual(hunger["source_provenance"]["quran_reference"], "106:4")
        f = "entries_bayna_print109_20261213.json"
        carrion = get(f, "bayna_print109_20261213_018")
        self.assertEqual(carrion["source_provenance"]["cross_reference"], N("جِيفَةٌ"))
