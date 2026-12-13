import json
from pathlib import Path
import unittest
from unicodedata import normalize

D = Path("assets/data")


def rows(file):
    return {e["id"]: e for e in json.loads((D / file).read_text())["entries"]}


class BaynaPrint151RightMiddleTest(unittest.TestCase):
    def test_motion_has_both_prepositions_and_verified_quran_boundary(self):
        new = rows("entries_bayna_print151_right_middle_20261213.json")
        turn = new["bayna_print151_20261213_004"]
        self.assertIn("رَوَغَانٌ", turn["grammar"][0])
        self.assertEqual(turn["source_provenance"]["quran_reference"], "37:91")
        self.assertEqual(turn["examples_ar"][1], normalize("NFC", "فَرَاغَ إِلَىٰ آلِهَتِهِمْ فَقَالَ أَلَا تَأْكُلُونَ."))
        want = new["bayna_print151_20261213_005"]
        self.assertEqual(want["source_provenance"]["cross_reference"], "رَغِبَ")
        self.assertTrue(all(x == "editorial_example_i3rab_reviewed" for x in want["example_evidence"]))

    def test_existing_refusal_no_false_printed_examples(self):
        row = rows("entries_bayna_textbook_v4u09_20261211.json")["bayna_textbook_v4u09_024"]
        self.assertEqual(row["source_provenance"]["cross_reference"], "رَفَضَ")
        self.assertEqual(row["source_provenance"]["evidence_scope"], "standalone_headword_and_cross_reference")
        self.assertNotIn("printed_source_example", row["example_evidence"])
        self.assertEqual(row["book_reference"]["printed_glossary_position"], 24)
