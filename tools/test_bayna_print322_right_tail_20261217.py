import json
import unicodedata
import unittest
from pathlib import Path
from validate_dictionary import load_corpus

DATA = Path(__file__).resolve().parents[1] / "assets" / "data"

def normalized(value):
    return unicodedata.normalize("NFC", value)

def entry(file, id):
    return next(e for e in json.loads((DATA / file).read_text())["entries"] if e["id"] == id)

class PrintedPage322RightTail(unittest.TestCase):
    def test_praying_person_does_not_replace_prayer_place(self):
        x = entry("entries_bayna_print322_right_tail_20261217.json", "bayna_print322_right_tail_20261217_1313")
        self.assertEqual(x["arabic"], normalized("مُصَلٍّ"))
        self.assertEqual(x["examples_ar"], [normalized("وَقَفَ الْمُصَلُّونَ لِلصَّلَاةِ.")])
        ids = {e["arabic"]: e["id"] for e in load_corpus()["entries"]}
        self.assertEqual(ids[normalized("مُصَلٍّ")], x["id"])
        self.assertEqual(ids[normalized("مُصَلًّى")], "l1u2_028")

    def test_cross_column_example_keeps_original_cards_and_column_metadata(self):
        x = entry("entries_advanced_institutions_20261025_b.json", "editorial_institution_20261025_b_011")
        y = entry("entries_level4_draft_01_02.json", "l4draft02_004")
        for r in (x,y):
            self.assertEqual(r["source_provenance"]["print_column"], "right")
            self.assertEqual(r["source_provenance"]["continued_in_print_column"], "left")
            self.assertEqual(r["examples_ar"][1], "أَعْمَلُ فِي مَصْلَحَةِ الْبَرِيدِ.")
        z = entry("entries_bayna_print322_right_tail_20261217.json", "bayna_print322_right_tail_20261217_1312")
        self.assertEqual(z["example_evidence"], ["printed_source_example"])
