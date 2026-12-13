import json
from pathlib import Path
import unittest
from unicodedata import normalize

ROOT = Path("assets/data")

def entry(filename, word_id):
    return next(e for e in json.loads((ROOT / filename).read_text())["entries"] if e["id"] == word_id)

class BaynaPrint153LeftMiddleTest(unittest.TestCase):
    def test_mercy_verb_distinguishes_prayer_from_quranic_declaration(self):
        x = entry("entries_bayna_textbook_v3u02_20261210.json", "bayna_textbook_v3u02_023")
        self.assertEqual(x["source_provenance"]["quran_reference"], "29:21")
        self.assertEqual(x["examples_ar"][1], normalize("NFC", "رَحِمَ اللَّهُ فُلَانًا."))
        self.assertIn(normalize("NFC", "وَإِلَيْهِ تُقْلَبُونَ."), x["examples_ar"][2])
        self.assertEqual(len(x["book_references"]), 2)

    def test_verbal_noun_keeps_headword_and_cross_reference(self):
        x = entry("entries.json", "l2u03_014")
        self.assertEqual(x["source_provenance"]["cross_reference"], "رَحِمَ")
        self.assertEqual(x["visual_verification"]["evidence_scope"], "standalone_headword_and_cross_reference")
        self.assertEqual(x["book_references"][0]["index"], 14)

    def test_divine_name_quote_stops_at_first_two_commands(self):
        x = entry("entries_bayna_print153_left_middle_20261213.json", "bayna_print153_20261213_014")
        self.assertEqual(x["arabic"], "رَحْمَانُ")
        self.assertEqual(x["examples_ar"], [normalize("NFC", "قُلِ ادْعُوا اللَّهَ أَوِ ادْعُوا الرَّحْمَنَ.")])
        self.assertEqual(x["antonyms"], [])
