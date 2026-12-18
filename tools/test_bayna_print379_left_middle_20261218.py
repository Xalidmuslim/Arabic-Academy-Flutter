import unittest
from unicodedata import normalize

from test_bayna_print377_right_20261218 import item, records


class Print379LeftMiddle(unittest.TestCase):
    def test_plural_relationships_and_existing_lesson_links(self):
        rows = records("entries_bayna_print379_left_middle_20261218.json")
        self.assertEqual([r["arabic"] for r in rows],
                         ["وَصَائِدُ", "وَصَائِفُ", "وِصَابٌ", "وِصَايَةٌ", "وُصَفَاءُ"])
        self.assertEqual([rows[i]["source_provenance"]["printed_cross_reference"] for i in (0,1,2,4)],
                         ["وَصِيدٌ", "وَصِيفٌ", "وَصِبٌ", "وَصِيفٌ"])
        self.assertIn("وَصِيفَةٌ", rows[1]["source_provenance"]["normative_related_singulars"])
        card = item("entries_level3_15_16.json", "l3u16_032")
        self.assertTrue(any(r.get("printed_lesson_page") == 279 for r in card["book_references"]))
        self.assertIn("وَصَفَ وَلِيدٌ مَنْظَرَ الْحَدِيقَةِ.", card["examples_ar"])
        self.assertIn(normalize("NFC", "صِفِ الصُّورَةَ عَلَى الْبِطَاقَةِ."), card["examples_ar"])
        self.assertEqual(card["source_provenance"]["quran_reference"], "16:62")
        for row in rows + [card]:
            p = row["source_provenance"]
            self.assertEqual((p["printed_page"], p["pdf_page"], p["print_segment"]), (379,382,"left_middle"))
            self.assertEqual(len(row["examples_ar"]), len(row["example_evidence"]))
