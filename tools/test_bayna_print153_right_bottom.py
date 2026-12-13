import json
from pathlib import Path
import unittest
from unicodedata import normalize

ROOT = Path("assets/data")

def entry(filename, word_id):
    return next(e for e in json.loads((ROOT / filename).read_text())["entries"] if e["id"] == word_id)

class BaynaPrint153RightBottomTest(unittest.TestCase):
    def test_welcome_same_id_holds_direct_and_prepositional_examples(self):
        x = entry("entries_verbs_social_20261025.json", "editorial_verbs_social_20261025_003")
        expected = ["رَحَّبَ أَبِي الْمَكَانَ لِيَسَعَ الضُّيُوفَ.", "رَحَّبَ أَبِي بِالضُّيُوفِ."]
        self.assertEqual(x["examples_ar"][:2], [normalize("NFC", s) for s in expected])
        self.assertEqual(x["book_references"][0]["printed_glossary_page"], 434)

    def test_be_spacious_keeps_print_and_comparison_vowels_separate(self):
        x = entry("entries_bayna_print153_right_bottom_20261213.json", "bayna_print153_20261213_008")
        p = x["source_provenance"]
        self.assertEqual(x["arabic"], "رَحُبَ")
        self.assertEqual(p["printed_verbal_noun"], "رَحْبٌ")
        self.assertEqual(p["comparison_verbal_nouns"], ["رُحْبٌ", "رَحَابَةٌ"])
        self.assertEqual(p["quran_reference"], "9:118")
        self.assertTrue(x["examples_ar"][0].endswith("وَضَاقَتْ عَلَيْهِمْ أَنْفُسُهُمْ."))
