import json
import unittest
from pathlib import Path
from unicodedata import normalize


class Topic2Cards37To45(unittest.TestCase):
    def test_examples_are_sourced_and_suffix_labels_stay_on_original_cards(self):
        names = ["entries.json", "entries_bayna_textbook_v1u2_20261208.json"]
        rows = {r["id"]: r for f in names for r in json.loads(
            (Path("assets/data") / f).read_text())["entries"]}
        ids = ["l1u2_007", "l1u4_027", "l1u2_030", "bayna_textbook_v1u2_040",
               "bayna_textbook_v1u2_041", "l1u2_003", "l1u2_004", "l1u4_031"]
        n = lambda s: normalize("NFC", s)
        for pos, k in zip([37, 38, 39, 40, 41, 43, 44, 45], ids):
            r = rows[k]
            self.assertTrue(any(x.get("printed_glossary_position") == pos and
                (x["book"], x["chapter"]) == (1, 2) for x in r["book_references"]))
            self.assertEqual(len(r["examples_ar"]), len(r["example_evidence"]))
            if pos in (38, 45):
                old_example = {38: "مَنْ هَذَا؟", 45: "هَذَا هُوَ الْمِعْطَفُ، يَا وَالِدِي."}[pos]
                idx = r["examples_ar"].index(n(old_example))
                self.assertEqual(r["example_evidence"][idx], "printed_textbook_lesson_example")
            else:
                self.assertEqual(r["example_evidence"][-1],
                    "editorial_example_i3rab_reviewed" if pos == 37 else "printed_textbook_lesson_example")
        self.assertEqual(rows[ids[3]]["arabic"].split(" (")[0], "ـهُ")
        self.assertEqual(rows[ids[4]]["arabic"].split(" (")[0], "ـهَا")
        self.assertEqual(rows[ids[4]]["examples_ar"][-2:], [n("أَرْضُهَا"), n("عَرْضُهَا")])
        self.assertEqual(rows[ids[5]]["example_evidence"][1], "printed_quran_full_verse")
