import unittest
from tools.test_bayna_print88_20261212 import N, get

PAGE = "entries_bayna_print114_20261213.json"

class Printed114Test(unittest.TestCase):
    def test_speaking_and_happening_are_distinct(self):
        tell = get(PAGE, "bayna_print114_20261213_008")
        happen = get("entries_bayna_textbook_v2u01_20261209.json", "bayna_textbook_v2u01_021")
        event = get("entries_level3_15_16.json", "l3u16_004")
        self.assertEqual(N(tell["arabic"]), N("حَدَّثَ"))
        self.assertEqual(N(happen["arabic"]), N("حَدَثَ"))
        self.assertEqual(N(event["arabic"]), N("حَدَثٌ"))
        self.assertEqual(happen["source_provenance"]["printed_page"], 114)
        self.assertEqual(happen["source_provenance"]["pdf_page"], 118)

    def test_two_iron_senses_keep_both_printed_quran_excerpts(self):
        row = get(PAGE, "bayna_print114_20261213_015")
        self.assertEqual(N(row["arabic"]), N("حَدِيدٌ"))
        self.assertIn(N("الْحَدِيدَ"), row["examples_ar"][0])
        self.assertIn(N("فَبَصَرُكَ"), row["examples_ar"][1])
        self.assertEqual(row["example_evidence"][:2], ["printed_source_example"] * 2)

    def test_delimiting_example_continues_across_columns(self):
        row = get("entries_bayna_textbook_v3u13_20261210.json", "bayna_textbook_v3u13_027")
        self.assertEqual(row["source_provenance"]["printed_page"], 114)
        self.assertIn(N("حَدِّدْ مَا تَحْتَاجُ إِلَيْهِ مِنْ مُسَاعَدَةٍ."), row["examples_ar"])
