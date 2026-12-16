import json
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "assets" / "data"

def entry(file, id):
    return next(e for e in json.loads((DATA / file).read_text())["entries"] if e["id"] == id)

class PrintedPage319LeftRest(unittest.TestCase):
    def test_long_entry_is_continued_not_duplicated(self):
        name = "entries_bayna_print319_left_rest_20261217.json"
        m = json.loads((DATA / "corpus_manifest.json").read_text())
        self.assertTrue(f"assets/data/{name}" in m["files"])
        x = entry(name, "bayna_print319_left_rest_20261217_1289")
        self.assertEqual(x["arabic"], "مَسِيرَةٌ")
        self.assertEqual(x["source_provenance"]["continued_on_printed_page"], 320)
        self.assertEqual(x["examples_ar"], [
            "مَنَعَ رِجَالُ الْأَمْنِ الْمَسِيرَةَ مِنْ دُخُولِ الْجَامِعَةِ.",
            "كَانَ بَيْنَ الْمَدِينَةِ وَالشَّامِ مَسِيرَةُ شَهْرٍ.",
        ])

    def test_existing_ids_and_exact_excerpt(self):
        for f,i in [
            ("entries_editorial_architecture_20261026.json", "editorial_architecture_20261026_093"),
            ("entries_practical_crafts_20261025.json", "editorial_crafts_20261025_004"),
        ]:
            x = entry(f, i)
            self.assertEqual(x["source_provenance"]["printed_page"], 319)
            self.assertEqual(x["examples_ar"][0], "ثَبَّتَ النَّجَّارُ الْمِسْمَارَ فِي الْخَشَبَةِ.")
        x = entry("entries_bayna_textbook_v3u15_20261208.json", "bayna_textbook_v3u15_038")
        self.assertEqual(x["book_references"][0]["chapter"], 15)
        self.assertEqual(x["examples_ar"][1], "مَسَّاكُمُ اللَّهُ بِالْخَيْرِ.")
        x = entry("entries_bayna_textbook_v4u08_20261211.json", "bayna_textbook_v4u08_042")
        self.assertEqual(x["book_references"][0]["chapter"], 8)
        self.assertEqual(x["examples_ar"][0], "إِنَّمَا الْمَسِيحُ عِيسَى ابْنُ مَرْيَمَ رَسُولُ اللَّهِ")
