import json
from pathlib import Path
import unittest


class BaynaPrint148LeftTopTest(unittest.TestCase):
    def test_calendar_keeps_textbook_ids_and_separate_dictionary_provenance(self):
        path = Path("assets/data/entries_bayna_textbook_v1u16_20261209.json")
        entries = {row["id"]: row for row in json.loads(path.read_text())["entries"]}
        for number in (14, 15):
            row = entries[f"bayna_textbook_v1u16_{number:03d}"]
            self.assertEqual(row["book_reference"]["printed_glossary_position"], number)
            self.assertEqual(row["source_provenance"]["printed_page"], 148)
            self.assertEqual(row["source_provenance"]["print_column"], "left")
            self.assertEqual(len(row["examples_ar"]), len(row["example_evidence"]))
            self.assertNotIn("printed_source_example", row["example_evidence"])

    def test_mind_and_possessive_entries_are_separate(self):
        path = Path("assets/data/entries_bayna_print148_left_top_20261213.json")
        rows = {row["id"]: row for row in json.loads(path.read_text())["entries"]}
        self.assertIn("أَذْهَانٌ", " ".join(rows["bayna_print148_20261213_010"]["grammar"]))
        row = rows["bayna_print148_20261213_011"]
        self.assertEqual(row["source_provenance"]["cross_reference"], "ذَاتُ")
        self.assertEqual(row["arabic"], "ذُو")
        for form in ("ذُو", "ذَا", "ذِي"):
            self.assertIn(form, " ".join(row["grammar"]))
