import json
import unittest
from pathlib import Path
from unicodedata import normalize


class Topic2Cards14To20(unittest.TestCase):
    def test_existing_ids_and_examples(self):
        basenames = ["entries.json", "entries_level2_11_12.json",
                     "entries_bayna_textbook_v1u2_20261208.json"]
        rows = {r["id"]: r for f in basenames for r in json.loads(
            (Path("assets/data") / f).read_text())["entries"]}
        ids = ["l1u2_008", "l1u2_009", "l1u2_026", "l2u11_009",
               "bayna_textbook_v1u2_018", "bayna_textbook_v1u2_019", "l1u2_023"]
        n = lambda s: normalize("NFC", s)
        for pos, k in enumerate(ids, 14):
            row = rows[k]
            self.assertTrue(any(r.get("printed_glossary_position") == pos and
                (r["book"], r["chapter"]) == (1, 2) for r in row["book_references"]))
            self.assertEqual(len(row["examples_ar"]), len(row["example_evidence"]))
            self.assertEqual(row["antonyms"], [])
            self.assertNotIn(" ", row["arabic"])
        moved = n("زُرْتُ جَدَّتِي فِي بَيْتِهَا.")
        self.assertNotIn(moved, rows[ids[0]]["examples_ar"])
        self.assertIn(moved, rows[ids[1]]["examples_ar"])
        self.assertEqual(rows[ids[2]]["example_evidence"][-1], "textbook_source_example")
        self.assertEqual(rows[ids[3]]["example_evidence"][0], "printed_quran_excerpt")
        self.assertEqual(rows[ids[5]]["source_provenance"]["quran_parallel_references"],
                         ["7:54", "10:3"])
