import json
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "assets" / "data"
F = "entries_bayna_print315_right_20261216.json"

def entry(file, id):
    return next(e for e in json.loads((DATA / file).read_text())["entries"] if e["id"] == id)

class PrintedPage315Right(unittest.TestCase):
    def test_exact_print_and_existing_homographs_remain_distinct(self):
        manifest = json.loads((DATA / "corpus_manifest.json").read_text())
        self.assertIn(f"assets/data/{F}", manifest["files"])
        rows = json.loads((DATA / F).read_text())["entries"]
        self.assertEqual([x["arabic"] for x in rows], ["مُرُوءَةٌ", "مُرُوجٌ", "مِرْيَةٌ", "مُزَاحِمٌ"])
        place = entry("entries.json", "l1u14_007")
        self.assertEqual(place["arabic"], "الْمَرْوَةُ")
        self.assertEqual(place["source_provenance"]["quran_reference"], "2:158")
        self.assertIn("إِنَّ الصَّفَا وَالْمَرْوَةَ مِنْ شَعَائِرِ اللَّهِ", place["examples_ar"])
        self.assertEqual(rows[2]["source_provenance"]["quran_reference"], "11:17")
        self.assertIn("فَلَا تَكُ فِي مِرْيَةٍ مِنْهُ", rows[2]["examples_ar"])

    def test_legacy_joking_and_farmer_ids_survive(self):
        joke = entry("entries_level3_07_08.json", "l3u08_004")
        self.assertEqual(joke["arabic"], "مُزَاحٌ")
        self.assertIn("الْجِدُّ", " ".join(joke["antonyms"]))
        farmer = entry("entries.json", "l2u06_009")
        src = farmer["source_provenance"]
        self.assertEqual((src["printed_page"], src["pdf_page"], src["print_column"]), (315, 318, "right"))
        self.assertEqual(src["printed_example_continuation"]["column"], "left")
        self.assertIn("يَجْنِي الْمُزَارِعُ مَا يَزْرَعُ.", farmer["examples_ar"])
