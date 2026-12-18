import unittest

from test_bayna_print377_right_20261218 import item, records

class Print377LeftTail(unittest.TestCase):
    def test_gecko_original_but_not_unsupported_claim(self):
        plural, gecko = records("entries_bayna_print377_left_tail_20261218.json")
        self.assertEqual(plural["source_provenance"]["printed_cross_reference"], "وَزَغَةٌ")
        self.assertIn("discrepancy_open", gecko["visual_verification"]["status"])
        self.assertFalse(gecko["source_provenance"]["hadith_verbatim_match"])
        self.assertNotIn("سَامَّةٌ", gecko["meaning_ar"])

    def test_print_continuation_and_existing_id(self):
        word = item("entries.json", "l1u5_026")
        self.assertEqual(word["book_reference"]["index"], 26)
        self.assertEqual(word["source_provenance"]["printed_pages_span"], [377,378])
        self.assertEqual(word["source_provenance"]["printed_quran_lexeme"], "وَزْنًا")
        self.assertIn("printed_quran_excerpt_nominal_not_verbal", word["example_evidence"])
