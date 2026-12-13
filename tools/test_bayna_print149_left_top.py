import json
from pathlib import Path
import unittest


def record(file, wanted):
    data = json.loads((Path("assets/data") / file).read_text())
    return next(row for row in data["entries"] if row["id"] == wanted)


class BaynaPrint149LeftTopTest(unittest.TestCase):
    def test_existing_plural_preserves_book_position_and_references_singular(self):
        row = record("entries_bayna_textbook_v1u14_20261209.json", "bayna_textbook_v1u14_021")
        self.assertEqual(row["book_reference"]["printed_glossary_position"], 21)
        self.assertEqual(row["source_provenance"]["cross_reference"], "رَأْسٌ")
        self.assertEqual(row["source_provenance"]["print_column"], "left")

    def test_vision_verb_and_opinion_are_distinct_existing_records(self):
        verb = record("entries.json", "l1u3_034")
        noun = record("entries.json", "l1u11_002")
        self.assertEqual(verb["arabic"], "رَأَى")
        self.assertEqual(noun["arabic"], "رَأْيٌ")
        self.assertEqual(verb["source_provenance"]["quran_reference"], "62:11")
        self.assertEqual(len(verb["additional_meanings_ar"]), 2)
        self.assertTrue(noun["additional_meanings_ar"])
        self.assertEqual(len(verb["examples_ar"]), len(verb["example_evidence"]))

    def test_pulmonary_adjective_is_independent(self):
        row = record("entries_bayna_print149_left_top_20261213.json", "bayna_print149_20261213_010")
        self.assertEqual(row["source_provenance"]["print_segment"], "left_top")
        self.assertEqual(row["example_evidence"], [
            "printed_source_example", "editorial_example_i3rab_reviewed",
        ])
