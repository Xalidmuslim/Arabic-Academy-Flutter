import json
from pathlib import Path
import unittest
from unicodedata import normalize

ROOT = Path("assets/data")

def entry(filename, word_id):
    return next(e for e in json.loads((ROOT / filename).read_text())["entries"] if e["id"] == word_id)

class BaynaPrint153LeftTopTest(unittest.TestCase):
    def test_departure_retains_print_difference_and_does_not_teach_birth_claim(self):
        x = entry("entries_bayna_textbook_v2u04_20261210.json", "bayna_textbook_v2u04_020")
        p = x["source_provenance"]
        self.assertEqual(p["printed_present"], "يَرْحُلُ")
        self.assertEqual(p["comparison_present"], "يَرْحَلُ")
        self.assertIn(normalize("NFC", "وُلِدَ الشَّافِعِيُّ فِي مَكَّةَ"), p["printed_example_raw"])
        self.assertIn(normalize("NFC", "نَشَأَ الشَّافِعِيُّ فِي مَكَّةَ"), x["examples_ar"][0])
        self.assertEqual(len(x["book_references"]), 2)

    def test_trip_preserves_two_plural_classes_and_two_verse_boundary(self):
        x = entry("entries.json", "l1u11_006")
        self.assertEqual(x["source_provenance"]["printed_plurals"], ["رِحْلَاتٌ", "رِحَلٌ"])
        self.assertEqual(x["source_provenance"]["quran_references"], ["106:1", "106:2"])
        self.assertIn(" ۝ ", x["examples_ar"][1])
        self.assertEqual(len(x["book_references"]), 2)

    def test_womb_and_kinship_and_verb_remain_separate(self):
        f = "entries_bayna_print153_left_top_20261213.json"
        noun = entry(f, "bayna_print153_20261213_011")
        self.assertEqual(noun["arabic"], "رَحِمٌ")
        self.assertEqual(noun["source_provenance"]["quran_references"], ["3:6", "8:75", "33:6"])
        self.assertIn("صِلَةُ الْقُرْبَى.", noun["additional_meanings_ar"])
        v = entry("entries_bayna_textbook_v3u02_20261210.json", "bayna_textbook_v3u02_023")
        self.assertEqual(v["arabic"], "رَحِمَ")
