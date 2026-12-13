import json
from pathlib import Path
import unittest
from unicodedata import normalize

D = Path("assets/data")

def entry(file, id):
    return next(e for e in json.loads((D / file).read_text())["entries"] if e["id"] == id)

class BaynaPrint152RightBottomTest(unittest.TestCase):
    def test_raise_distinguishes_child_and_livestock_and_preserves_quote_bounds(self):
        v = entry("entries.json", "l1u8_025")
        self.assertIn(normalize("NFC", "الْمَاشِيَةَ"), " ".join(v["additional_meanings_ar"]))
        self.assertEqual(v["examples_ar"][2], normalize("NFC", "وَقُلْ رَبِّ ارْحَمْهُمَا كَمَا رَبَّيَانِي صَغِيرًا."))
        self.assertEqual(v["source_provenance"]["quran_reference"], "17:24")
        self.assertEqual(v["example_evidence"][:3], ["printed_source_example"] * 3)
        self.assertEqual(v["book_references"][1]["printed_glossary_page"], 201)

    def test_spring_has_its_own_season_entry(self):
        s = entry("entries.json", "l1u10_011")
        self.assertEqual(s["source_provenance"]["printed_page"], 152)
        self.assertIn(normalize("NFC", "وَتَخْضَرُّ الْأَشْجَارُ"), s["examples_ar"][0])
        self.assertEqual(s["antonyms"], [])

    def test_two_months_have_separate_identities_and_columns(self):
        f = "entries_bayna_textbook_v1u16_20261209.json"
        later = entry(f, "bayna_textbook_v1u16_017")
        earlier = entry(f, "bayna_textbook_v1u16_018")
        self.assertEqual(later["source_provenance"]["hijri_month_number"], 4)
        self.assertEqual(earlier["source_provenance"]["hijri_month_number"], 3)
        self.assertEqual(earlier["source_provenance"]["continuation_print_column"], "left")
        self.assertEqual(earlier["source_provenance"]["print_column"], "right")
        self.assertTrue(any("الث" in x for x in later["synonyms"]))
        self.assertEqual(earlier["antonyms"], [])
        self.assertEqual(later["antonyms"], [])
