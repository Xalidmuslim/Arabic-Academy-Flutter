import json
from pathlib import Path
import unittest
from unicodedata import normalize


def get(file, wanted):
    p = Path("assets/data") / file
    return next(row for row in json.loads(p.read_text())["entries"] if row["id"] == wanted)


class BaynaPrint150RightTopTest(unittest.TestCase):
    def test_existing_adjective_keeps_print_and_lesson_distinct(self):
        row = get("entries_bayna_textbook_v3u13_20261210.json", "bayna_textbook_v3u13_034")
        self.assertEqual(row["book_reference"]["printed_glossary_position"], 34)
        self.assertEqual(row["source_provenance"]["printed_page"], 150)
        self.assertEqual(row["source_provenance"]["printed_plural"], "رَوَائِعُ")
        self.assertIn(normalize("NFC", "رُوَّعٌ"), row["grammar"][0])

    def test_milk_verb_and_participle_are_separate(self):
        f = "entries_bayna_print150_right_top_20261213.json"
        verb = get(f, "bayna_print150_20261213_003")
        participle = get(f, "bayna_print150_20261213_004")
        self.assertEqual(verb["arabic"], "رَابَ")
        self.assertIn("يَرُوبُ", verb["grammar"][0])
        self.assertEqual(participle["source_provenance"]["cross_reference"], "رَبَضَ")
        self.assertEqual(verb["source_provenance"]["pdf_page"], 154)
