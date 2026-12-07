"""Printed page 58: distinguish a cross-reference from actual examples."""
import unittest
from tools.test_bayna_print56_open_20261207 import read

class Print58OpenTest(unittest.TestCase):
    def test_first_four_headings_and_verse(self):
        file = "entries_bayna_print58_20261207.json"
        self.assertIn("assets/data/" + file, read("corpus_manifest.json")["files"])
        rows = read(file)["entries"][:4]
        self.assertEqual([r["arabic"] for r in rows], ["اِنْتِصَارٌ","اِنْتَصَبَ","اِنْتَصَرَ","اِنْتَصَفَ"])
        self.assertEqual(rows[0]["source_provenance"]["cross_reference"], "اِنْتَصَرَ")
        self.assertEqual([r["example_evidence"].count("printed_source_example") for r in rows],[0,1,3,1])
        for row in rows:
            self.assertEqual((row["source_provenance"]["printed_page"], row["source_provenance"]["pdf_page"]), (58,62))
        self.assertTrue(rows[2]["examples_ar"][2].endswith("فَلَا تَنْتَصِرَانِ﴾"))
        self.assertEqual(rows[3]["antonyms"], [])
