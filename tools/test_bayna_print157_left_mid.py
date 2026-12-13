import json
import unittest
from pathlib import Path
from unicodedata import normalize

ROOT=Path("assets/data")

def entry(name,ident):
    return next(e for e in json.loads((ROOT/name).read_text())["entries"] if e["id"]==ident)

class BaynaPrint157LeftMidTest(unittest.TestCase):
    def test_concession_and_coercion_are_distinct_with_index_retained(self):
        e=entry("entries_bayna_textbook_v2u01_20261209.json","bayna_textbook_v2u01_032")
        self.assertEqual(e["arabic"],"رَغْمَ")
        self.assertEqual(e["book_references"][0]["printed_glossary_position"],32)
        self.assertEqual(e["source_provenance"]["printed_headword"],"رَغْمٌ")
        self.assertIn("كُرْهٍ",e["additional_meanings_ar"][0])
        self.assertIn(normalize("NFC","بِالرَّغْمِ مِنْ أَنَّ"),e["examples_ar"][1])

    def test_foam_is_a_distinct_headword_and_loaded(self):
        name="entries_bayna_print157_left_mid_20261214.json"
        e=entry(name,"bayna_print157_20261214_007")
        self.assertEqual(e["arabic"],"رُغْوَةٌ")
        self.assertEqual(e["source_provenance"]["printed_page"],157)
        self.assertEqual(e["example_evidence"][:2],["printed_source_example"]*2)
        self.assertIn(f"assets/data/{name}",(ROOT/"corpus_manifest.json").read_text())

    def test_loaf_keeps_original_id_and_explicit_printed_plural(self):
        e=entry("entries_editorial_culinary_20261026.json","editorial_culinary_20261026_032")
        self.assertEqual(e["arabic"],"رَغِيفٌ")
        self.assertEqual(e["source_provenance"]["printed_plurals"],["أَرْغِفَةٌ"])
        self.assertIn("رُغْفَانٌ",e["grammar"][0])
