"""Four opening headings, after the previous page's continued definition."""
import unittest
from tools.test_bayna_print56_open_20261207 import read

class Print57OpenTest(unittest.TestCase):
    def test_new_entries_and_printed_examples(self):
        file = "entries_bayna_print57_20261207.json"
        self.assertIn("assets/data/" + file, read("corpus_manifest.json")["files"])
        rows = read(file)["entries"][:3]
        self.assertEqual([r["arabic"] for r in rows], ["اِمْرُؤٌ", "اِمْرَأَةٌ", "اِنْبَغَى"])
        self.assertIn("﴿لِكُلِّ امْرِئٍ مِنْهُمْ يَوْمَئِذٍ شَأْنٌ يُغْنِيهِ﴾", rows[0]["examples_ar"])
        self.assertIn("﴿وَامْرَأَتُهُ حَمَّالَةَ الْحَطَبِ﴾", rows[1]["examples_ar"])
        for row in rows:
            self.assertEqual(row["source_provenance"]["pdf_page"], 61)
            self.assertEqual(row["source_provenance"]["printed_page"], 57)

    def test_existing_privilege_card_receives_only_a_printed_cross_reference(self):
        e = next(x for x in read("entries_level4_draft_09_10.json")["entries"] if x["id"] == "l4u09_024")
        self.assertEqual(e["source_provenance"]["cross_reference"], "اِمْتَازَ")
        self.assertIn("قَلَّلَ الْمُدِيرُ امْتِيَازَاتِ الْحِسَابِ.",e["examples_ar"])
        self.assertNotIn("printed_source_example",e["example_evidence"])
