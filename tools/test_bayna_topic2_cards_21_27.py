import json
import unittest
from pathlib import Path
from unicodedata import normalize


class Topic2Cards21To27(unittest.TestCase):
    def test_existing_words_and_example_scope(self):
        names = ["entries.json", "entries_bayna_textbook_v1u2_20261208.json"]
        rows = {r["id"]: r for f in names for r in json.loads(
            (Path("assets/data") / f).read_text())["entries"]}
        ids = ["l1u2_036", "level1_topic1_023", "demo7", "bayna_textbook_v1u2_025",
               "l1u2_012", "l1u2_013"]
        n = lambda s: normalize("NFC", s)
        for pos, k in zip([21, 23, 24, 25, 26, 27], ids):
            r = rows[k]
            self.assertNotIn(" ", r["arabic"])
            self.assertTrue(any(x.get("printed_glossary_position") == pos and
                (x["book"], x["chapter"]) == (1, 2) for x in r["book_references"]))
            self.assertEqual(len(r["examples_ar"]), len(r["example_evidence"]))
        prayer, ten, aunt = [rows[ids[i]] for i in [0, 3, 5]]
        self.assertIn(n("تُصَلِّي"), prayer["examples_ar"][-1])
        self.assertEqual(prayer["example_evidence"][-1], "printed_textbook_lesson_example")
        self.assertEqual(ten["additional_meanings_ar"], [])
        self.assertIn(n("عَمَّتَيْنِ"), " ".join(aunt["grammar"]))
        self.assertNotIn("source_provenance", aunt)
