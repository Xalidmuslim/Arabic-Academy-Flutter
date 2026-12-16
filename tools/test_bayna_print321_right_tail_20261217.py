import json
import unicodedata
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "assets" / "data"

def norm(s):
    return unicodedata.normalize("NFC", s)

def entry(file, id):
    return next(e for e in json.loads((DATA / file).read_text())["entries"] if e["id"] == id)

class PrintedPage321RightTail(unittest.TestCase):
    def test_plural_is_diptote_and_points_to_the_printed_singular(self):
        name = "entries_bayna_print321_right_tail_20261217.json"
        m = json.loads((DATA / "corpus_manifest.json").read_text())
        self.assertIn(f"assets/data/{name}", m["files"])
        x = entry(name, "bayna_print321_right_tail_20261217_1302")
        self.assertEqual(x["arabic"], "مَصَائِبُ")
        self.assertEqual(x["source_provenance"]["cross_reference"], "مُصِيبَةٌ")
        self.assertEqual(x["examples_ar"], [norm("صَبَرَ الرَّجُلُ عَلَى مَصَائِبَ شَدِيدَةٍ.")])
        self.assertEqual(x["example_evidence"], ["editorial_example_i3rab_reviewed"])

    def test_sip_and_affected_person_match_print_without_losing_existing_cards(self):
        x = entry("entries_bayna_textbook_v3u16_20261208.json", "bayna_textbook_v3u16_058")
        self.assertTrue(any(r["chapter"] == 16 for r in x["book_references"]))
        self.assertEqual(x["examples_ar"][0], norm("يَمُصُّ الْعَصِيرَ بِالْقَصَبَةِ."))
        self.assertIn(norm("مَصَصْتُ"), x["grammar"][0])
        x = entry("entries_adjectives_context_20261025.json", "ind_adjective_context_20261025_192")
        self.assertEqual(x["source_provenance"]["printed_page"], 321)
        self.assertEqual(x["examples_ar"][:2], [norm("أَحْمَدُ مُصَابٌ بِمَرَضٍ خَطِيرٍ."), norm("كَانَ عَدَدُ الْمُصَابِينَ فِي الْحَادِثِ قَلِيلًا.")])
        self.assertEqual(x["example_evidence"][2], "editorial_example_i3rab_reviewed")
