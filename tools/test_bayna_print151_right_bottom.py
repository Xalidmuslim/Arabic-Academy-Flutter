import json
from pathlib import Path
import unittest
from unicodedata import normalize

D = Path("assets/data")


def rows(file):
    return {e["id"]: e for e in json.loads((D / file).read_text())["entries"]}


class BaynaPrint151RightBottomTest(unittest.TestCase):
    def test_watch_and_sleep_keep_printed_and_editorial_evidence_distinct(self):
        watch = rows("entries_verbs_learning_20261025.json")["editorial_verbs_learning_20261025_037"]
        self.assertEqual(watch["example_evidence"], ["printed_source_example"] * 2 + ["editorial_example_i3rab_reviewed"])
        self.assertIn(normalize("NFC", "رَاقِبِ اللَّهَ"), watch["examples_ar"][1])
        sleep = rows("entries_bayna_print151_right_bottom_20261213.json")["bayna_print151_20261213_009"]
        self.assertEqual(sleep["source_provenance"]["cross_reference"], "رَقَدَ")
        self.assertNotIn("printed_source_example", sleep["example_evidence"])

    def test_passenger_uses_left_column_continuation_without_new_id(self):
        row = rows("entries.json")["l2u04_023"]
        self.assertEqual(row["source_provenance"]["continuation_print_column"], "left")
        self.assertEqual(row["source_provenance"]["printed_plural"], normalize("NFC", "رُكَّابٌ"))
        self.assertEqual(row["examples_ar"][1], normalize("NFC", "لِيُسَلِّمِ الرَّاكِبُ عَلَى الرَّاجِلِ."))
        self.assertTrue(row["book_references"])
