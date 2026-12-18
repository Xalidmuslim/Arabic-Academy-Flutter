import unittest

from test_bayna_print377_right_20261218 import item, records

class Print377LeftTop(unittest.TestCase):
    def test_roots_crossreference_and_existing_ids(self):
        rows = records("entries_bayna_print377_left_top_20261218.json")
        self.assertEqual([r["arabic"] for r in rows], ["وَرِمَ", "وَرَمٌ", "وُرُودٌ"])
        self.assertEqual(rows[0]["source_provenance"]["printed_present"], "يَرِمُ")
        self.assertEqual(rows[1]["source_provenance"]["printed_plural"], "أَوْرَامٌ")
        self.assertEqual(rows[2]["source_provenance"]["printed_cross_reference"], "وَرْدٌ")
        self.assertTrue(rows[2]["additional_meanings_ar"])
        vein = item("entries_editorial_health_anatomy_20261027.json", "editorial_health_anatomy_20261027_029")
        ministry = item("entries_bayna_textbook_v3u03_20261210.json", "bayna_textbook_v3u03_048")
        self.assertEqual(vein["source_provenance"]["quran_reference"], "50:16")
        self.assertEqual(vein["example_evidence"].count("printed_quran_excerpt"), 1)
        self.assertEqual(ministry["example_evidence"].count("printed_source_example"), 1)
        for r in [*rows, vein, ministry]:
            for k in ("source_provenance", "visual_verification"):
                self.assertEqual(tuple(r[k][x] for x in ("printed_page","pdf_page","print_column","print_segment")), (377,380,"left","left_top"))
