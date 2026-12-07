"""Printed p.55 middle of right column: reconcile existing IDs with the scan."""
import json
import unittest
from pathlib import Path

BASE = Path(__file__).resolve().parents[1] / "assets/data"

def rows(name):
    return json.loads((BASE / name).read_text())["entries"]

class Print55RightMid(unittest.TestCase):
    def test_new_words_and_retained_ids(self):
        new = rows("entries_bayna_print55_20261207.json")
        self.assertEqual([r["arabic"] for r in new[5:7]], ["اِلْتَبَسَ", "اِلْتَجَأَ"])
        self.assertEqual([r["id"] for r in new[5:7]], ["bayna_print55_20261207_006", "bayna_print55_20261207_007"])
        keep = [
            ("entries_daily_education_20261025.json", "editorial_daily_education_20261025_067", "قَدَّمَ طَلَبَ الِالْتِحَاقِ بِالْمَعْهَدِ.", 0),
            ("entries.json", "l2u05_035", "الْتَحَقَ أَخِي بِكُلِّيَّةِ الطِّبِّ.", 2),
            ("entries_verbs_learning_20261025.json", "editorial_verbs_learning_20261025_093", "اِلْتَحَقَ الْوَلَدُ بِالْمَدْرَسَةِ هَذَا الْعَامَ.", 2),
        ]
        for f,i,e,n in keep:
            r=next(r for r in rows(f) if r["id"]==i)
            self.assertEqual(r["source_provenance"]["printed_page"], 55)
            self.assertEqual(r["source_provenance"]["pdf_page"], 59)
            self.assertIn(e,r["examples_ar"])
            self.assertEqual(r["example_evidence"].count("printed_source_example"), n)
        self.assertEqual(new[5]["example_evidence"], ["printed_source_example"])
        self.assertEqual(new[6]["antonyms"], [])
