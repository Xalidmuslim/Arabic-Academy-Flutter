import unittest
from tools.test_bayna_print88_20261212 import N, get

PAGE = "entries_bayna_print112_20261213.json"

class Printed112Test(unittest.TestCase):
    def test_four_hbb_headwords_remain_distinct(self):
        for num, head in [(14, "حَبٌّ"), (16, "حِبٌّ"), (17, "حَبَّ")]:
            row = get(PAGE, f"bayna_print112_20261213_{num:03d}")
            self.assertEqual(N(row["arabic"]), N(head))
        love = get("entries_bayna_textbook_v3u16_20261208.json", "bayna_textbook_v3u16_023")
        self.assertEqual(N(love["arabic"]), N("حُبٌّ"))
        rare = get(PAGE, "bayna_print112_20261213_017")
        self.assertEqual(rare["source_provenance"]["printed_verb_forms"], [N("يُحِبُّ"), N("حُبًّا")])
        self.assertIn(N("يَحِبُّ"), rare["grammar"][0])

    def test_verb_has_two_uses_and_the_pronoun_in_verse(self):
        row = get(PAGE, "bayna_print112_20261213_003")
        self.assertEqual(row["source_provenance"]["printed_page"], 112)
        self.assertEqual(row["source_provenance"]["pdf_page"], 116)
        self.assertEqual(row["source_provenance"]["quran_reference"], "11:43")
        self.assertIn(N("الْمَوْجُ"), row["examples_ar"][0])
        self.assertIn(N("مَضَى"), row["additional_meanings_ar"][0])

    def test_feminine_title_does_not_replace_existing_study_sense(self):
        row = get("entries_bayna_textbook_v4u02_20261211.json", "bayna_textbook_v4u02_031")
        self.assertEqual(N(row["arabic"]), N("حَامِلٌ"))
        self.assertIn(N("يَرْفَعُ"), row["meaning_ar"])
        self.assertIn(N("الْمَرْأَةُ"), row["additional_meanings_ar"][0])
        self.assertIn(N("حَامِلَةٌ"), row["grammar"][0])
        self.assertEqual(row["source_provenance"]["printed_page"], 112)
