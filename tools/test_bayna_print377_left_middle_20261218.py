import unittest

from test_bayna_print377_right_20261218 import item, records

class Print377LeftMiddle(unittest.TestCase):
    def test_separates_printed_homographs_and_untagged_verses(self):
        burden, ministers, restrain = records("entries_bayna_print377_left_middle_20261218.json")
        self.assertEqual([r["arabic"] for r in (burden, ministers, restrain)], ["وِزْرٌ", "وُزَرَاءُ", "وَزَعَ"])
        self.assertEqual(burden["source_provenance"]["quran_references"], ["6:164","17:15","35:18","39:7"])
        self.assertEqual(restrain["source_provenance"]["quran_references"], ["27:17","27:83","41:19"])
        self.assertEqual(ministers["source_provenance"]["printed_cross_reference"], "وَزِيرٌ")
        distribute = item("entries_level2_07_08.json","l2u08_031")
        self.assertEqual(distribute["source_provenance"]["printed_present"], "يُوَزِّعُ")
        self.assertEqual(distribute["example_evidence"].count("printed_source_example"), 3)
        for r in (burden, ministers, restrain, distribute):
            self.assertEqual(r["source_provenance"]["printed_page"], 377)
            self.assertEqual(r["visual_verification"]["print_segment"], "left_middle")
