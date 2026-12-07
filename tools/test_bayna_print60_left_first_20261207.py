"""First new headword of the left column, not the running header."""
import unittest
from tools.test_bayna_print56_open_20261207 import read
class Print60LeftFirst(unittest.TestCase):
    def test_source_and_two_checked_examples(self):
        a=read("entries_bayna_print60_20261207.json")["entries"][5]
        self.assertEqual(a["arabic"],"اِنْعَطَفَ")
        self.assertEqual(a["source_provenance"]["pdf_page"],64)
        self.assertEqual(a["example_evidence"].count("printed_source_example"),2)
        self.assertIn("فَانْقَلَبَتِ السَّيَّارَةُ",a["examples_ar"][0])
