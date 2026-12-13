import json
from pathlib import Path
import unittest
from unicodedata import normalize

ROOT = Path("assets/data")

def entry(file, id):
    return next(e for e in json.loads((ROOT / file).read_text())["entries"] if e["id"] == id)

class BaynaPrint152LeftMiddleTest(unittest.TestCase):
    def test_strong_motion_has_exact_printed_quote_and_imperative(self):
        shake = entry("entries_bayna_print152_left_middle_20261213.json", "bayna_print152_20261213_014")
        self.assertEqual(shake["source_provenance"]["printed_present"], normalize("NFC", "يَرُجُّ"))
        self.assertEqual(shake["examples_ar"][0], normalize("NFC", "رُجَّ زُجَاجَةَ الدَّوَاءِ قَبْلَ اسْتِعْمَالِهَا."))
        self.assertEqual(shake["examples_ar"][1], normalize("NFC", "إِذَا رُجَّتِ الْأَرْضُ رَجًّا."))

    def test_hope_remains_anchored_to_the_original_textbook_reference(self):
        hope = entry("entries_verbs_social_20261025.json", "editorial_verbs_social_20261025_052")
        self.assertEqual(hope["book_references"][0]["printed_glossary_page"], 201)
        self.assertEqual(hope["source_provenance"]["quran_reference"], "4:104")
        self.assertEqual(hope["examples_ar"][1], normalize("NFC", "فَإِنَّهُمْ يَأْلَمُونَ كَمَا تَأْلَمُونَ وَتَرْجُونَ مِنَ اللَّهِ مَا لَا يَرْجُونَ."))
        self.assertEqual(hope["example_evidence"][2], "editorial_example_i3rab_reviewed")

    def test_cross_reference_and_month_do_not_replace_stable_ids(self):
        men = entry("entries_bayna_textbook_v2u01_20261209.json", "bayna_textbook_v2u01_031")
        self.assertEqual(men["source_provenance"]["cross_reference"], "رَجُلٌ")
        self.assertEqual(men["visual_verification"]["evidence_scope"], "standalone_headword_and_cross_reference")
        rajab = entry("entries_bayna_textbook_v1u16_20261209.json", "bayna_textbook_v1u16_019")
        self.assertEqual(rajab["source_provenance"]["hijri_month_number"], 7)
        self.assertTrue(rajab["source_provenance"]["printed_sacred_month"])
