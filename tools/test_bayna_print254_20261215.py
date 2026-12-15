import json
import unicodedata
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "assets" / "data"
RIGHT = "entries_bayna_print254_right_20261215.json"
LEFT = "entries_bayna_print254_left_20261215.json"


def n(s):
    return unicodedata.normalize("NFC", s)


def read(name):
    return json.loads((DATA / name).read_text())


def card(name, identifier):
    obj = read(name)
    return next(e for e in (obj["entries"] if isinstance(obj, dict) else obj) if e["id"] == identifier)


class Print254(unittest.TestCase):
    def test_inventory_and_substantive_source_discrepancy(self):
        manifest = read("corpus_manifest.json")["files"]
        for file, col, names in (
            (RIGHT, "right", ("فَجَرَ", "فَجَّرَ", "فَجَعَ", "فُجْلٌ", "فَجِيعَةٌ", "فَحِيحٌ")),
            (LEFT, "left", ("فَخَّارٌ", "فَخَامَةٌ", "فَخِذٌ", "فَخَرَ", "فَخْمٌ", "فَدَى", "فِدْيَةٌ", "فَرَّ", "فَرَائِضُ")),
        ):
            self.assertIn(f"assets/data/{file}", manifest)
            batch = read(file)
            self.assertEqual((batch["printed_page"], batch["pdf_page"], batch["print_column"]), (254, 259, col))
            self.assertEqual([x["arabic"] for x in batch["entries"]], list(map(n, names)))
        x = card("entries_bayna_textbook_v2u16_20261210.json", "bayna_textbook_v2u16_042")
        self.assertIn(n("صَخْرٌ رُسُوبِيٌّ"), x["usage_note_ar"])
        self.assertIn("https://www.usgs.gov/faqs/what-coal", x["sources"])
        self.assertTrue(x["book_references"])

    def test_receipt_of_verbatim_verse_excerpts(self):
        for file, identifier, ref, evidence, position in (
            (RIGHT, "bayna_print254_right_20261215_695", "18:33", "printed_quran_excerpt", 0),
            (LEFT, "bayna_print254_left_20261215_700", "55:14", "printed_quran_full_verse", 1),
            (LEFT, "bayna_print254_left_20261215_705", "37:107", "printed_quran_full_verse", 1),
            (LEFT, "bayna_print254_left_20261215_706", "2:196", "printed_quran_excerpt", 1),
            (LEFT, "bayna_print254_left_20261215_707", "51:50", "printed_quran_full_verse", 1),
        ):
            x = card(file, identifier)
            self.assertEqual(x["source_provenance"]["quran_reference"], ref)
            self.assertEqual(x["example_evidence"][position], evidence)
        x = card(LEFT, "bayna_print254_left_20261215_707")
        self.assertEqual(x["source_provenance"]["second_quran_reference"], "33:16")
        self.assertEqual(x["example_evidence"][2], "printed_quran_excerpt")
