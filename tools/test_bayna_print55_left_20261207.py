"""Regression checks for manuscript evidence and an existing page-55 card."""
import json
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "assets" / "data"


class Print55LeftTest(unittest.TestCase):
    def test_printed_examples_and_prior_id(self):
        def items(name):
            return json.loads((DATA / name).read_text())["entries"]
        tail = items("entries_bayna_print55_20261207.json")[8:11]
        self.assertEqual([x["arabic"] for x in tail], ["اِلْتَفَّ", "اِلْتَقَطَ", "اِلْتَقَمَ"])
        old = next(x for x in items("entries_verbs_nature_20261025.json")
                   if x["id"] == "editorial_verbs_nature_20261025_016")
        self.assertEqual(old["source_group"], "independent_daily_verbs_not_book_collated")
        ref, = old["book_references"]
        self.assertEqual(
            (ref["book"], ref["part"], ref["chapter"], ref["source_type"], ref["printed_glossary_position"],
             ref["printed_glossary_page"], ref["pdf_glossary_page"], ref["printed_lesson_page"], ref["pdf_lesson_page"]),
            (3, 2, 9, "print_textbook_index_position", 16, 384, 200, 207, 23),
        )
        self.assertEqual(old["examples_ar"], [
            "﴿وَلَا يَلْتَفِتْ مِنْكُمْ أَحَدٌ﴾",
            "اِلْتَفَتَ الطِّفْلُ عِنْدَ سَمَاعِ اسْمِهِ.",
        ])
        self.assertEqual(tail[1]["examples_ar"][-1], "﴿يَلْتَقِطْهُ بَعْضُ السَّيَّارَةِ﴾")
        self.assertEqual(tail[2]["examples_ar"][0], "﴿فَالْتَقَمَهُ الْحُوتُ وَهُوَ مُلِيمٌ﴾")
        for card in [*tail, old]:
            self.assertEqual(card["source_provenance"]["printed_page"], 55)
            self.assertEqual(card["source_provenance"]["pdf_page"], 59)
