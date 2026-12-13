import json
from pathlib import Path
import unittest
from unicodedata import normalize

D = Path("assets/data")


def rows(file):
    return {e["id"]: e for e in json.loads((D / file).read_text())["entries"]}


class BaynaPrint152RightTopTest(unittest.TestCase):
    def test_profit_noun_and_verb_keep_distinct_page_attribution(self):
        data = rows("entries.json")
        profit = data["l2u06_022"]
        earn = data["l2u06_035"]
        self.assertEqual(profit["source_provenance"]["printed_page"], 151)
        self.assertEqual(profit["source_provenance"]["continuation_printed_page"], 152)
        self.assertEqual(earn["source_provenance"]["printed_page"], 152)
        self.assertEqual(earn["arabic"], "رَبِحَ")

    def test_bind_preserves_both_printed_vowels_and_excerpt_boundary(self):
        bind = rows("entries_verbs_learning_20261025.json")["editorial_verbs_learning_20261025_068"]
        self.assertEqual(bind["source_provenance"]["printed_present"], "يَرْبِطُ")
        self.assertEqual(bind["book_references"][0]["printed_headword"], "رَبَطَ / يَرْبُطُ")
        self.assertEqual(bind["source_provenance"]["quran_reference"], "18:14")
        self.assertTrue(bind["examples_ar"][1].endswith(normalize("NFC", "رَبُّ السَّمَاوَاتِ وَالْأَرْضِ.")))

    def test_recline_is_dictionary_witness_not_scriptural_text(self):
        animal = rows("entries_bayna_print152_right_top_20261213.json")["bayna_print152_20261213_002"]
        self.assertIn("يَرْبِضُ", animal["grammar"][0])
        self.assertEqual(animal["example_evidence"], ["printed_source_example"])
        self.assertNotIn("quran_reference", animal["source_provenance"])
