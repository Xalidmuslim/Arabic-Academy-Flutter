import unittest
from tools.test_bayna_print88_20261212 import N, get

PAGE = "entries_bayna_print111_20261213.json"

class Printed111Test(unittest.TestCase):
    def test_two_homographs_remain_distinct(self):
        adjective = get("entries_bayna_textbook_v4u05_20261211.json", "bayna_textbook_v4u05_014")
        verb = get(PAGE, "bayna_print111_20261213_009")
        self.assertEqual(N(adjective["arabic"]), N("حَاضِرٌ"))
        self.assertEqual(N(verb["arabic"]), N("حَاضَرَ"))
        self.assertEqual(verb["source_provenance"]["printed_page"], 111)
        self.assertEqual(verb["source_provenance"]["pdf_page"], 115)

    def test_lexical_variant_and_exception_witnesses(self):
        edge = get("entries_practical_crafts_20261025.json", "editorial_crafts_20261025_070")
        self.assertEqual(edge["source_provenance"]["printed_headword"], N("حَافَّةٌ"))
        self.assertIn(N("حَافَةٌ"), edge["usage_note_ar"])
        exception = get(PAGE, "bayna_print111_20261213_005")
        self.assertIn(N("جَاءَ الطُّلَّابُ حَاشَا مُحَمَّدًا."), exception["examples_ar"])
        self.assertIn(N("لِلْجَرِّ"), exception["usage_note_ar"])

    def test_active_and_passive_quotations_are_separate(self):
        audit = get("entries_bayna_textbook_v2u11_20261210.json", "bayna_textbook_v2u11_022")
        self.assertEqual(audit["source_provenance"]["printed_page"], 111)
        self.assertIn(N("فَسَوْفَ يُحَاسَبُ حِسَابًا يَسِيرًا"), audit["examples_ar"])
        self.assertEqual(audit["example_evidence"][:2], ["printed_source_example"] * 2)
