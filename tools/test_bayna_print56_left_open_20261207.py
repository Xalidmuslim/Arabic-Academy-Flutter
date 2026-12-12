"""Keep the first three left-column witnesses distinct from other senses."""
import unittest
from tools.test_bayna_print56_open_20261207 import read

class Print56LeftOpenTest(unittest.TestCase):
    def test_witnesses_and_headwords(self):
        rows = read("entries_bayna_print56_20261207.json")["entries"][8:11]
        self.assertEqual([x["arabic"] for x in rows], ["اِمْتَزَجَ", "اِمْتَشَقَ", "اِمْتَصَّ"])
        for r, count in zip(rows, [1, 1, 2]):
            extra = ["editorial_example_i3rab_reviewed"] if r["arabic"] == "اِمْتَصَّ" else []
            self.assertEqual(r["example_evidence"], ["printed_source_example"] * count + extra)
            self.assertEqual(r["source_provenance"]["printed_page"], 56)
            self.assertEqual(r["source_provenance"]["pdf_page"], 60)
        self.assertEqual(rows[0]["examples_ar"], ["اِمْتَزَجَ الْمَاءُ بِاللَّبَنِ، فَلَا يُرَى لَهُ أَثَرٌ."])
        self.assertIn("يَمْتَصُّ الْإِسْفَنْجُ الْمَاءَ.", rows[2]["examples_ar"])
