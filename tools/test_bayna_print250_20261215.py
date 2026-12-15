import json
import unicodedata
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "assets" / "data"
RIGHT = "entries_bayna_print250_right_20261215.json"
LEFT = "entries_bayna_print250_left_20261215.json"


def n(s):
    return unicodedata.normalize("NFC", s)


def read(name):
    return json.loads((DATA / name).read_text())


def card(name, identifier):
    return next(e for e in read(name)["entries"] if e["id"] == identifier)


class Print250(unittest.TestCase):
    def test_inventory_and_cross_references(self):
        manifest = read("corpus_manifest.json")["files"]
        for file, col, names in (
            (RIGHT, "right", ("غَنَّى", "غَنِيَ", "غَنِيمَةٌ", "غَوَّاصَةٌ", "غَوَانٍ", "غَوْغَاءُ", "غَوَى", "غَيَاهِبُ")),
            (LEFT, "left", ("غَيْثٌ", "غَيِدَ", "غَيْظٌ", "غَيْمٌ", "غَيْهَبٌ", "غَيُورٌ", "غُيُومٌ")),
        ):
            self.assertIn(f"assets/data/{file}", manifest)
            batch = read(file)
            self.assertEqual((batch["printed_page"], batch["pdf_page"], batch["print_column"]), (250, 255, col))
            self.assertEqual([x["arabic"] for x in batch["entries"]], list(map(n, names)))
        for file, identifier, target in (
            (RIGHT, "bayna_print250_right_20261215_652", "غَانِيَةٌ"),
            (RIGHT, "bayna_print250_right_20261215_655", "غَيْهَبٌ"),
            (LEFT, "bayna_print250_left_20261215_662", "غَيْمٌ"),
            ("entries_nouns_time_planning_20261026.json", "editorial_time_20261026_080", "غَابَ"),
        ):
            self.assertEqual(card(file, identifier)["source_provenance"]["cross_reference"], n(target))

    def test_recitation_boundaries_and_retained_ids(self):
        for file, identifier, ref, evidence, position in (
            (LEFT, "bayna_print250_left_20261215_656", "31:34", "printed_quran_excerpt", 1),
            (LEFT, "bayna_print250_left_20261215_658", "9:15", "printed_quran_full_verse", 1),
            (RIGHT, "bayna_print250_right_20261215_654", "53:2", "printed_quran_full_verse", 0),
        ):
            x = card(file, identifier)
            self.assertEqual(x["source_provenance"]["quran_reference"], ref)
            self.assertEqual(x["example_evidence"][position], evidence)
        for file, identifier, ref, column in (
            ("entries_bayna_textbook_v4u05_20261211.json", "bayna_textbook_v4u05_035", "4:6", "right"),
            ("entries_bayna_textbook_v2u03_20261210.json", "bayna_textbook_v2u03_049", "1:7", "left"),
            ("entries_bayna_textbook_v2u02_20261209.json", "bayna_textbook_v2u02_039", "13:11", "left"),
        ):
            x = card(file, identifier)
            self.assertTrue(x["book_references"])
            p = x["source_provenance"]
            self.assertEqual((p["quran_reference"], p["printed_page"], p["print_column"]), (ref, 250, column))
        self.assertIn(n("غُيُرٌ"), card(LEFT, "bayna_print250_left_20261215_661")["grammar"][0])
