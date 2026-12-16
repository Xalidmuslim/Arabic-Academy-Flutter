import json
import unittest
from unicodedata import normalize
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "assets" / "data"

def entry(file, id):
    return next(e for e in json.loads((DATA / file).read_text())["entries"] if e["id"] == id)

class PrintedPage318LeftRest(unittest.TestCase):
    def test_exact_printed_quran_examples_and_new_cards(self):
        name = "entries_bayna_print318_left_rest_20261216.json"
        m = json.loads((DATA / "corpus_manifest.json").read_text())
        self.assertTrue(f"assets/data/{name}" in m["files"])
        rows = json.loads((DATA / name).read_text())["entries"]
        self.assertEqual([x["arabic"] for x in rows], ["مُسَجًّى", "مَسَخَ", "مَسَدٌ"])
        self.assertEqual(rows[2]["examples_ar"], ["فِي جِيدِهَا حَبْلٌ مِنْ مَسَدٍ"])
        self.assertEqual(rows[2]["source_provenance"]["quran_reference"], "111:5")
        for f, i in [("entries_level2_09_10.json", "l2u10_021"), ("entries_verbs_home_20261025.json", "editorial_verbs_home_20261025_040")]:
            x = entry(f, i)
            self.assertEqual(x["examples_ar"][3], "وَامْسَحُوا بِرُءُوسِكُمْ وَأَرْجُلَكُمْ")
            self.assertEqual(x["example_evidence"][3], "printed_quran_excerpt_fatha_reading")

    def test_existing_ids_and_fatha_on_joy_headword(self):
        x = entry("entries_level3_15_16.json", "l3u16_018")
        self.assertEqual(x["arabic"], normalize("NFC", "مَسَرَّةٌ"))
        self.assertEqual(x["source_provenance"]["printed_page"], 318)
        self.assertEqual(x["book_references"][0]["chapter"], 16)
        x = entry("entries_bayna_textbook_v4u06_20261211.json", "bayna_textbook_v4u06_031")
        self.assertEqual(x["book_references"][0]["chapter"], 6)
        self.assertTrue(x["additional_meanings_ar"])
