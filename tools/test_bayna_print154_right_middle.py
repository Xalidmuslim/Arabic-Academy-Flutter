import json
from pathlib import Path
import unittest
from unicodedata import normalize

ROOT = Path("assets/data")

def entry(filename, word_id):
    return next(e for e in json.loads((ROOT / filename).read_text())["entries"] if e["id"] == word_id)

class BaynaPrint154RightMiddleTest(unittest.TestCase):
    def test_inexpensive_keeps_price_antonyms(self):
        e = entry("entries.json", "l1u12_027")
        self.assertEqual(e["source_provenance"]["printed_page"], 154)
        self.assertEqual(e["source_provenance"]["pdf_page"], 158)
        self.assertIn("ثَمِينٌ", e["antonyms"])
        self.assertEqual(e["examples_ar"][0], normalize("NFC", "الذَّهَبُ غَالٍ وَالْحَدِيدُ رَخِيصٌ."))

    def test_return_preserves_four_source_senses_and_verse_limits(self):
        e = entry("entries_verbs_learning_20261025.json", "editorial_verbs_learning_20261025_024")
        self.assertEqual(len(e["source_provenance"]["printed_sense_glosses"]), 4)
        self.assertEqual(e["examples_ar"][1], normalize("NFC", "وَرَدَّ اللَّهُ الَّذِينَ كَفَرُوا بِغَيْظِهِمْ"))
        self.assertEqual(e["examples_ar"][5], normalize("NFC", "ثُمَّ رَدَدْنَا لَكُمُ الْكَرَّةَ عَلَيْهِمْ"))
        self.assertEqual(e["book_references"][0]["index"], 60)

    def test_cloak_preserves_textbook_link_and_source_plural(self):
        e = entry("entries_bayna_textbook_v4u11_20261211.json", "bayna_textbook_v4u11_022")
        self.assertEqual(e["source_provenance"]["printed_plural"], "أَرْدِيَةٌ")
        self.assertEqual(e["book_reference"]["printed_lesson_page"], 279)
        self.assertEqual(e["antonyms"], [])
        self.assertEqual(e["examples_ar"][0], normalize("NFC", "يَلْبَسُ الْحَاجُّ فِي الْعُمْرَةِ أَوِ الْحَجِّ إِزَارًا وَرِدَاءً."))
