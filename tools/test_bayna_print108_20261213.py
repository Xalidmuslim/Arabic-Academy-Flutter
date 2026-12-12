import unittest
from tools.test_bayna_print88_20261212 import N, get

class Printed108Test(unittest.TestCase):
    def test_device_preserves_book_and_quranic_vowels(self):
        item = get("entries_level2_15_16.json", "l2u16_013")
        self.assertEqual(N(item["arabic"]), N("جِهَازٌ"))
        self.assertEqual(item["source_provenance"]["printed_headword"], N("جِهَازٌ"))
        self.assertEqual(item["source_provenance"]["quran_headword_variant"], N("جَهَازٌ"))
        self.assertEqual(item["source_provenance"]["quran_reference"], "12:70")
        self.assertIn(N("بِجَهَازِهِمْ"), item["examples_ar"][0])
    def test_nominal_and_verbal_effort_stay_distinct(self):
        f = "entries_bayna_print108_20261213.json"
        verb = get(f, "bayna_print108_20261213_006")
        noun = get("entries_level2_07_08.json", "l2u08_016")
        plural = get(f, "bayna_print108_20261213_013")
        self.assertEqual(verb["source_provenance"]["printed_verb_forms"], [N("يَجْهَدُ"), N("جَهْدًا")])
        self.assertEqual(N(noun["arabic"]), N("جُهْدٌ"))
        self.assertEqual(plural["source_provenance"]["cross_reference"], N("جُهْدٌ"))
