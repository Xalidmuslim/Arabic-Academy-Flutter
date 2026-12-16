import json
import unicodedata
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "assets" / "data"

def normalized(value):
    return unicodedata.normalize("NFC", value)

def entry(file, id):
    return next(e for e in json.loads((DATA / file).read_text())["entries"] if e["id"] == id)

class PrintedPage323RightTail(unittest.TestCase):
    def test_chewing_example_crosses_columns_and_preserves_printed_vowel(self):
        x = entry("entries_bayna_print323_right_tail_20261217.json", "bayna_print323_right_tail_20261217_1321")
        self.assertEqual(x["source_provenance"]["continued_in_print_column"], "left")
        self.assertEqual(x["examples_ar"], [normalized("كَانَ يَمْضَغُ الطَّعَامَ قَبْلَ بَلْعِهِ.")])
        self.assertIn("يَمْضَغُ", x["grammar"][0])
        self.assertIn("يَمْضُغُ", x["grammar"][0])

    def test_need_verse_does_not_absorb_further_words(self):
        x = entry("entries_bayna_textbook_v4u12_20261212.json", "bayna_textbook_v4u12_051")
        self.assertEqual(x["examples_ar"][2], normalized("أَمَّنْ يُجِيبُ الْمُضْطَرَّ إِذَا دَعَاهُ"))
        self.assertEqual(x["example_evidence"][2], "printed_quran_excerpt")
        self.assertEqual(x["source_provenance"]["quran_reference"], "27:62")
        self.assertTrue(any(r["chapter"] == 12 for r in x["book_references"]))
