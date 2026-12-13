import json
from pathlib import Path
import unittest
from unicodedata import normalize

D = Path("assets/data")
NEW = "entries_bayna_print150_left_bottom_20261213.json"


def get(file, id_):
    return next(e for e in json.loads((D / file).read_text())["entries"] if e["id"] == id_)


class BaynaPrint150LeftBottomTest(unittest.TestCase):
    def test_existing_rest_and_provider_retain_textbook_positions(self):
        rest = get("entries.json", "l2u02_003")
        provider = get("entries_bayna_textbook_v3u16_20261208.json", "bayna_textbook_v3u16_029")
        self.assertEqual(rest["book_references"][1]["printed_glossary_position"], 23)
        self.assertEqual(provider["book_reference"]["printed_glossary_position"], 29)
        self.assertEqual(rest["source_provenance"]["pdf_page"], 154)
        self.assertEqual(provider["source_provenance"]["additional_quran_reference"], "51:58")
        self.assertEqual(provider["example_evidence"][:2], ["printed_source_example"] * 2)

    def test_new_words_preserve_witnesses_and_no_book_links(self):
        going, deterrent, mature = [get(NEW, f"bayna_print150_20261213_{i:03d}") for i in (13, 15, 17)]
        self.assertIn("يَرُوحُ", going["grammar"][0])
        self.assertEqual(going["source_provenance"]["hadith_reference"], "سنن ابن ماجه 2775")
        self.assertTrue(going["examples_ar"][0].endswith("يَوْمَ الْقِيَامَةِ."))
        self.assertEqual(deterrent["arabic"], "رَادِعٌ")
        self.assertEqual(mature["examples_ar"][0], normalize("NFC", "أُولَٰئِكَ هُمُ الرَّاشِدُونَ."))
        self.assertTrue(all(not w["book_references"] for w in (going, deterrent, mature)))
