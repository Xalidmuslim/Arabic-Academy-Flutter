"""Finish printed 56 without losing the last article's continuation on 57."""
import unittest
from tools.test_bayna_print56_open_20261207 import read

class Print56EndTest(unittest.TestCase):
    def test_headwords_and_cross_page_evidence(self):
        rows = read("entries_bayna_print56_20261207.json")["entries"][14:20]
        self.assertEqual([r["arabic"] for r in rows],
                         ["اِمْتَلَأَ", "اِمْتِلَاءٌ", "اِمْتَلَكَ", "اِمْتِنَاعٌ", "اِمْتَنَعَ", "اِمْتَهَنَ"])
        self.assertEqual(rows[1]["source_provenance"]["cross_reference"], "اِمْتَلَأَ")
        self.assertEqual(rows[3]["source_provenance"]["cross_reference"], "اِمْتَنَعَ")
        self.assertEqual(rows[-1]["source_provenance"]["printed_page"], 56)
        self.assertEqual(rows[-1]["source_provenance"]["continuation"]["printed_page"], 57)
        self.assertEqual(rows[-1]["source_provenance"]["continuation"]["pdf_page"], 61)
        self.assertEqual(rows[-1]["examples_ar"][1], "لَا تَمْتَهِنْ مَنْ هُوَ أَقَلُّ مِنْكَ.")
