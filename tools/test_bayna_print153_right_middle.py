import json
from pathlib import Path
import unittest
from unicodedata import normalize

ROOT = Path("assets/data")

def entry(filename, word_id):
    return next(e for e in json.loads((ROOT / filename).read_text())["entries"] if e["id"] == word_id)

class BaynaPrint153RightMiddleTest(unittest.TestCase):
    def test_derivation_does_not_conflate_the_two_attested_senses(self):
        f = "entries_bayna_print153_right_middle_20261213.json"
        verb = entry(f, "bayna_print153_20261213_004")
        adjective = entry(f, "bayna_print153_20261213_005")
        self.assertEqual(verb["source_provenance"]["quran_reference"], "11:91")
        self.assertTrue(verb["examples_ar"][1].startswith("وَلَوْلَا رَهْطُكَ"))
        self.assertEqual(adjective["source_provenance"]["quran_reference"], "16:98")
        self.assertIn(normalize("NFC", "رَحْمَةِ اللَّهِ"), adjective["meaning_ar"])

    def test_baggage_keeps_old_textbook_link_and_stops_at_printed_boundary(self):
        x = entry("entries_bayna_textbook_v4u04_20261211.json", "bayna_textbook_v4u04_022")
        self.assertEqual(x["source_provenance"]["quran_reference"], "12:62")
        self.assertEqual(x["examples_ar"][1], "وَقَالَ لِفِتْيَانِهِ اجْعَلُوا بِضَاعَتَهُمْ فِي رِحَالِهِمْ.")
        self.assertEqual(x["book_reference"]["printed_glossary_position"], 22)
        self.assertEqual(x["example_evidence"][:2], ["printed_source_example"] * 2)
