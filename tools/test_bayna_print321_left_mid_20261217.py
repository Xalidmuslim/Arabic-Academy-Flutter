import json
import unicodedata
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "assets" / "data"

def normalized(value):
    return unicodedata.normalize("NFC", value)

def entry(file, id):
    return next(e for e in json.loads((DATA / file).read_text())["entries"] if e["id"] == id)

class PrintedPage321LeftMiddle(unittest.TestCase):
    def test_interests_and_destinies_match_print_spelling(self):
        name = "entries_bayna_print321_left_mid_20261217.json"
        m = json.loads((DATA / "corpus_manifest.json").read_text())
        self.assertIn(f"assets/data/{name}", m["files"])
        entries = json.loads((DATA / name).read_text())["entries"]
        self.assertEqual([x["arabic"] for x in entries], ["مَصَالِحُ", "مَصَايِرُ"])
        self.assertEqual(entries[1]["source_provenance"]["cross_reference"], "مَصِيرٌ")
        self.assertIn("مَصَائِرُ", entries[1]["grammar"][0])
        self.assertEqual(entries[1]["example_evidence"], ["editorial_example_i3rab_reviewed"])

    def test_existing_book_cards_and_context_are_still_linked(self):
        x = entry("entries_bayna_textbook_v2u04_20261210.json", "bayna_textbook_v2u04_048")
        self.assertTrue(any(r["chapter"] == 4 for r in x["book_references"]))
        self.assertEqual(x["source_provenance"]["cross_reference"], "مَصْنَعٌ")
        x = entry("entries_level3_01_02.json", "l3u01_028")
        self.assertTrue(any(r["chapter"] == 1 for r in x["book_references"]))
        self.assertEqual(x["examples_ar"][0], normalized("أَقْرَأُ جُزْءًا كُلَّ لَيْلَةٍ فِي الْمُصْحَفِ."))
        self.assertEqual(x["example_evidence"], ["printed_source_example"] * 3 + ["editorial_example_i3rab_reviewed"])
        self.assertIn(normalized("الْمُصْحَفُ الْإِمَامُ"), x["usage_note_ar"])
