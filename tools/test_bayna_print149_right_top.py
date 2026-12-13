import json
from pathlib import Path
import unittest


def entry(file, wanted):
    data = json.loads((Path("assets/data") / file).read_text())
    return next(row for row in data["entries"] if row["id"] == wanted)


class BaynaPrint149RightTopTest(unittest.TestCase):
    def test_existing_entries_keep_textbook_references(self):
        for file, id_, pos in (
            ("entries_nouns_health_20261025.json", "ind_noun_health_20261025_056", 28),
            ("entries_semantic_disambiguation_20261025.json", "semantic_polysemy_20261025_065", 19),
        ):
            row = entry(file, id_)
            self.assertEqual(row["book_references"][0]["printed_glossary_position"], pos)
            self.assertEqual(row["source_provenance"]["printed_page"], 149)
            self.assertEqual(row["source_provenance"]["pdf_page"], 153)
            self.assertEqual(len(row["example_evidence"]), len(row["examples_ar"]))

    def test_repair_verb_checks_real_and_figurative_meanings(self):
        row = entry("entries_bayna_print149_right_top_20261213.json", "bayna_print149_20261213_002")
        self.assertEqual(row["arabic"], "رَأَبَ")
        self.assertIn("يَرْأَبُ", row["grammar"][0])
        self.assertIn("اِرْأَبْ", row["grammar"][0])
        self.assertEqual(len(row["additional_meanings_ar"]), 1)
        self.assertEqual(row["example_evidence"], [
            "printed_source_example", "editorial_example_i3rab_reviewed",
        ])
