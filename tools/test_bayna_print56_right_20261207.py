"""Printed page 56, right column: distinct evidence and older stable IDs."""
import unittest
from tools.test_bayna_print56_open_20261207 import read

class Page56RightTest(unittest.TestCase):
    def test_new_headwords_and_witnesses(self):
        rows = read("entries_bayna_print56_20261207.json")["entries"][3:8]
        self.assertEqual([x["arabic"] for x in rows],
                         ["اِمْتَثَلَ", "اِمْتَحَنَ", "اِمْتَدَّ", "اِمْتِدَادٌ", "اِمْتَدَحَ"])
        self.assertEqual([x["example_evidence"].count("printed_source_example") for x in rows],
                         [2, 2, 2, 0, 3])
        self.assertIn("﴿أُولَئِكَ الَّذِينَ امْتَحَنَ اللَّهُ قُلُوبَهُمْ لِلتَّقْوَى﴾",rows[1]["examples_ar"])

    def test_older_cards_distinguish_examples_from_cross_reference(self):
        for name, ident in (
            ("entries_rights_procedures_20261025.json", "editorial_procedures_20261025_001"),
            ("entries.json", "l2u05_020"),
            ("entries_daily_education_20261025.json", "editorial_daily_education_20261025_014"),
            ("entries_nouns_education_20261025.json", "ind_noun_education_20261025_059"),
        ):
            with self.subTest(ident=ident):
                x = next(e for e in read(name)["entries"] if e["id"] == ident)
                self.assertEqual(x["source_provenance"]["printed_page"], 56)
                self.assertEqual(x["source_provenance"]["evidence_scope"], "standalone_headword_and_cross_reference")
                self.assertNotIn("printed_source_example", x["example_evidence"])
