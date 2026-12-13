import json
from pathlib import Path
import unittest
from unicodedata import normalize

ROOT = Path("assets/data")

def rows():
    return json.loads((ROOT / "entries_bayna_print152_left_top_20261213.json").read_text())["entries"]

class BaynaPrint152LeftTopTest(unittest.TestCase):
    def test_entries_begin_after_the_calendar_continuation(self):
        data = rows()
        self.assertEqual([e["arabic"] for e in data], [normalize("NFC", x) for x in ("رَتَعَ", "رَتَّلَ", "رَثٌّ")])
        self.assertTrue(all(e["source_provenance"]["print_column"] == "left" for e in data))
        self.assertTrue(all(e["source_provenance"]["printed_page"] == 152 for e in data))

    def test_graze_preserves_distinction_between_indicative_and_verse(self):
        graze = rows()[0]
        self.assertEqual(graze["source_provenance"]["printed_present"], "يَرْتَعُ")
        self.assertEqual(graze["source_provenance"]["quran_word_form"], "يَرْتَعْ")
        self.assertEqual(graze["examples_ar"][1], normalize("NFC", "أَرْسِلْهُ مَعَنَا غَدًا يَرْتَعْ وَيَلْعَبْ وَإِنَّا لَهُ لَحَافِظُونَ."))

    def test_recitation_boundaries_and_printed_clothing_contrast(self):
        _, recite, worn = rows()
        self.assertEqual(recite["source_provenance"]["quran_reference"], "73:4")
        self.assertEqual(recite["examples_ar"][1], normalize("NFC", "أَوْ زِدْ عَلَيْهِ وَرَتِّلِ الْقُرْآنَ تَرْتِيلًا."))
        self.assertTrue(worn["antonyms"][0].startswith("جَدِيدٌ"))
        self.assertIn("رِثَاثٌ", worn["grammar"][0])
