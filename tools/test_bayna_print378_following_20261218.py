import unittest
from unicodedata import normalize

from test_bayna_print377_right_20261218 import item, records


class Print378Following(unittest.TestCase):
    def test_five_headwords_preserve_existing_curriculum_links(self):
        pillow_verb, capacity = records("entries_bayna_print378_right_tail_left_head_20261218.json")
        self.assertEqual([r["arabic"] for r in (pillow_verb, capacity)], [normalize("NFC", s) for s in ("وَسَّدَ", "وُسْعٌ")])
        self.assertIn("لِغَيْرِ أَهْلِهِ", pillow_verb["examples_ar"][1])
        self.assertEqual(capacity["source_provenance"]["quran_reference"], "2:286")
        dirt = item("entries_level2_09_10.json", "l2u10_002")
        middle = item("entries_bayna_textbook_v2u13_20261210.json", "bayna_textbook_v2u13_047")
        roomy = item("entries_bayna_textbook_v3u16_20261208.json", "bayna_textbook_v3u16_062")
        self.assertFalse(dirt["book_reference"]["official_end_glossary_checked"])
        self.assertEqual(middle["book_reference"]["printed_glossary_position"], 47)
        self.assertEqual(roomy["book_reference"]["printed_glossary_position"], 62)
        self.assertEqual(roomy["source_provenance"]["quran_reference"], "2:255")
        self.assertEqual(middle["source_provenance"]["quran_reference"], "2:143")
        self.assertIn("left", middle["source_provenance"]["continues_in_print_column"])
        for r in (pillow_verb, capacity, dirt, middle, roomy):
            p = r["source_provenance"]
            self.assertEqual((p["printed_page"], p["pdf_page"]), (378, 381))
            self.assertEqual(len(r["examples_ar"]), len(r["example_evidence"]))
