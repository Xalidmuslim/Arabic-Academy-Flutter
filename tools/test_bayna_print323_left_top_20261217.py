import json
import unicodedata
import unittest
from pathlib import Path
from validate_dictionary import load_corpus

DATA = Path(__file__).resolve().parents[1] / "assets" / "data"

def normalized(value):
    return unicodedata.normalize("NFC", value)

def entry(file, id):
    return next(e for e in json.loads((DATA / file).read_text())["entries"] if e["id"] == id)

class PrintedPage323LeftTop(unittest.TestCase):
    def test_track_changes_vowel_without_changing_original_id(self):
        names = {e["arabic"]: e["id"] for e in load_corpus()["entries"]}
        self.assertEqual(names["مِضْمَارٌ"], "ind_noun_transport_20261026_122")
        self.assertNotIn("مَضْمَارٌ", names)
        x = entry("entries_nouns_transport_20261025.json", "ind_noun_transport_20261026_122")
        self.assertEqual(x["source_provenance"]["printed_headword"], "مِضْمَارٌ")
        self.assertEqual(x["source_provenance"]["printed_page"], 323)
        self.assertIn(normalized("تَدَرَّبَ الرِّيَاضِيُّ عَلَى الْمِضْمَارِ."), x["examples_ar"])

    def test_excerpt_and_kitchen_cross_reference(self):
        name = "entries_bayna_print323_left_top_20261217.json"
        x = entry(name, "bayna_print323_left_top_20261217_1322")
        self.assertEqual(x["examples_ar"][2], normalized("وَمَضَى مَثَلُ الْأَوَّلِينَ"))
        self.assertEqual(x["source_provenance"]["quran_reference"], "43:8")
        x = entry(name, "bayna_print323_left_top_20261217_1323")
        self.assertEqual(x["source_provenance"]["cross_reference"], "مَطْبَخٌ")
        self.assertEqual(x["example_evidence"], ["editorial_example_i3rab_reviewed"])
