"""Three more printed headwords and the active vocalization attested on the scan."""
import unittest
from tools.test_bayna_print56_open_20261207 import read

class Print56LeftMidTest(unittest.TestCase):
    def test_exact_printed_active_and_distinct_examples(self):
        rows = read("entries_bayna_print56_20261207.json")["entries"][11:14]
        self.assertEqual([x["arabic"] for x in rows], ["اِمْتَطَى", "اِمْتَعَضَ", "اِمْتَقَعَ"])
        self.assertEqual([x["example_evidence"] for x in rows], [["printed_source_example"], ["printed_source_example"], ["printed_source_example"] * 2])
        self.assertEqual(rows[-1]["examples_ar"][1], "اِمْتَقَعَ وَجْهُهَا مِنَ الْخَجَلِ.")
        self.assertIn("اُمْتُقِعَ", " ".join(rows[-1]["grammar"]))
        self.assertEqual(rows[-1]["source_provenance"]["printed_page"], 56)
