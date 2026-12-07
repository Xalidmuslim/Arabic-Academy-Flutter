"""Printed page 56 first four entries, stable old ID and exact witnesses."""
import json
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "assets" / "data"
def read(name):
    return json.loads((DATA / name).read_text())

class Print56OpenTest(unittest.TestCase):
    def test_printed_headwords_and_stable_id(self):
        file = "entries_bayna_print56_20261207.json"
        self.assertIn("assets/data/" + file, read("corpus_manifest.json")["files"])
        rows = read(file)["entries"][:3]
        self.assertEqual([x["arabic"] for x in rows],
                         ["اِلْتَهَمَ", "الَّتِي", "اِمْتَازَ"])
        self.assertIn("﴿وَامْتَازُوا الْيَوْمَ أَيُّهَا الْمُجْرِمُونَ﴾", rows[2]["examples_ar"])
        old = next(x for x in read("entries_practical_crafts_20261025.json")["entries"]
                   if x["id"] == "editorial_crafts_20261025_063")
        self.assertIn("اِلْتَوَى الْحَبْلُ حَوْلَ الْعَمُودِ.", old["examples_ar"])
        for x in [*rows, old]:
            self.assertEqual(x["source_provenance"]["printed_page"], 56)
            self.assertEqual(x["source_provenance"]["pdf_page"], 60)
