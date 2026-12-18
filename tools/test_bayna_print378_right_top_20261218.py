import unittest

from test_bayna_print377_right_20261218 import item, records

class Print378RightTop(unittest.TestCase):
    def test_headwords_and_two_stable_ids(self):
        pillows, medal = records("entries_bayna_print378_right_top_20261218.json")
        self.assertEqual([r["arabic"] for r in (pillows, medal)], ["وَسَائِدُ","وِسَامٌ"])
        self.assertEqual(pillows["source_provenance"]["printed_cross_reference"], "وِسَادَةٌ")
        means = item("entries_bayna_textbook_v2u02_20261209.json","bayna_textbook_v2u02_060")
        self.assertEqual(means["book_reference"]["index"], 94)
        self.assertEqual(means["source_provenance"]["printed_cross_reference"], "وَسِيلَةٌ")
        minister = item("entries_bayna_textbook_v3u15_20261208.json","bayna_textbook_v3u15_051")
        pillow = item("entries_level3_07_08.json","l3u07_025")
        self.assertEqual(minister["source_provenance"]["quran_reference"], "20:29")
        self.assertIn("ضَعِ الْوِسَادَةَ تَحْتَ رَأْسِكَ.", pillow["examples_ar"])
        for r in (pillows, means, medal, minister, pillow):
            for p in (r["source_provenance"],r["visual_verification"]):
                self.assertEqual((p["printed_page"],p["pdf_page"],p["print_column"]),(378,381,"right"))
