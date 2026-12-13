import unittest
from tools.test_bayna_print88_20261212 import N, get

PAGE = "entries_bayna_print119_20261213.json"

class Printed119Test(unittest.TestCase):
    def test_transitive_and_constricted_are_distinct(self):
        transitive = get(PAGE, "bayna_print119_20261213_005")
        constricted = get(PAGE, "bayna_print119_20261213_006")
        self.assertEqual(N(transitive["arabic"]), N("حَصَرَ"))
        self.assertEqual(N(constricted["arabic"]), N("حَصِرَ"))
        self.assertEqual(constricted["source_provenance"]["quran_reference"], "4:90")
        self.assertEqual((constricted["source_provenance"]["printed_page"], constricted["source_provenance"]["pdf_page"]), (119, 123))

    def test_obtaining_and_occurring_are_separate_senses(self):
        row = get("entries_bayna_textbook_v2u05_20261210.json", "bayna_textbook_v2u05_027")
        self.assertEqual(N(row["arabic"]), N("حَصَلَ"))
        self.assertIn(N("وَقَعَ"), " ".join(row["additional_meanings_ar"]))
        self.assertIn(N("عَلَى"), " ".join(row["grammar"]))
        self.assertIn(N("حَادِثٌ أَلِيمٌ"), " ".join(row["examples_ar"]))

    def test_plural_points_to_the_fort_not_the_horse(self):
        row = get(PAGE, "bayna_print119_20261213_013")
        self.assertEqual(N(row["arabic"]),N("حُصُونٌ"))
        self.assertEqual(N(row["source_provenance"]["cross_reference"]),N("حِصْنٌ"))
