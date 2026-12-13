import json
from pathlib import Path
import unittest
from unicodedata import normalize

ROOT = Path("assets/data")

def entry(filename, word_id):
    return next(e for e in json.loads((ROOT / filename).read_text())["entries"] if e["id"] == word_id)

class BaynaPrint153LeftBottomTest(unittest.TestCase):
    def test_mill_variants_share_the_existing_textbook_id(self):
        x = entry("entries_bayna_textbook_v4u16_20261212.json", "bayna_textbook_v4u16_027")
        self.assertEqual(x["source_provenance"]["printed_headword_variants"], ["رَحًى", "رَحًا"])
        self.assertEqual(x["source_provenance"]["printed_plurals"], ["أَرْحَاءٌ", "أَرْحِيَةٌ"])
        self.assertEqual(x["book_reference"]["printed_glossary_position"], 27)

    def test_merciful_pedagogical_example_is_not_mislabeled_as_hadith(self):
        x = entry("entries_bayna_print153_left_bottom_20261213.json", "bayna_print153_20261213_016")
        self.assertEqual(x["source_provenance"]["quran_reference"], "2:163")
        self.assertEqual(x["source_provenance"]["non_quran_printed_example_type"], "dictionary_editorial_example_not_hadith_quote")
        self.assertTrue(x["examples_ar"][1].startswith(normalize("NFC", "كُنْ رَحِيمًا بِالصِّغَارِ")))

    def test_prosperity_retains_link_and_opposites(self):
        x = entry("entries_bayna_textbook_v2u09_20261210.json", "bayna_textbook_v2u09_028")
        self.assertEqual(x["book_reference"]["printed_glossary_position"], 28)
        self.assertTrue(x["examples_ar"][0].endswith("فَعَاشُوا فِي ضِيقٍ."))
        self.assertIn("فَقْرٌ", " ".join(x["antonyms"]))
