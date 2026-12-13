import json
from pathlib import Path
import unittest
from unicodedata import normalize

D = Path("assets/data/entries_bayna_print151_left_top_20261213.json")


class BaynaPrint151LeftTopTest(unittest.TestCase):
    def test_headwords_and_their_exact_boundaries(self):
        rows = json.loads(D.read_text())["entries"]
        self.assertEqual([x["arabic"] for x in rows], ["رَامَ", "رَاهِبٌ", "رَاوَدَ"])
        self.assertTrue(all(x["source_provenance"]["print_column"] == "left" for x in rows))
        self.assertTrue(all(not x["book_references"] for x in rows))
        self.assertIn("رَوْمٌ وَمَرَامٌ", rows[0]["grammar"][0])
        self.assertEqual(rows[1]["source_provenance"]["printed_plural"], "رُهْبَانٌ")
        self.assertEqual(rows[1]["source_provenance"]["quran_reference"], "9:31")
        self.assertEqual(rows[2]["source_provenance"]["additional_quran_reference"], "12:23")
        self.assertEqual(rows[2]["examples_ar"][2], normalize("NFC", "وَرَاوَدَتْهُ الَّتِي هُوَ فِي بَيْتِهَا عَنْ نَفْسِهِ."))
        self.assertEqual(rows[2]["example_evidence"], ["printed_source_example"] * 4)
