import json
import unicodedata
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "assets" / "data"
RIGHT = "entries_bayna_print245_right_20261215.json"
LEFT = "entries_bayna_print245_left_20261215.json"


def n(s):
    return unicodedata.normalize("NFC", s)


def read(name):
    return json.loads((DATA / name).read_text())


def card(name, identifier):
    return next(e for e in read(name)["entries"] if e["id"] == identifier)


class Print245(unittest.TestCase):
    def test_inventory_and_phonological_contrasts(self):
        manifest = read("corpus_manifest.json")["files"]
        for file, col, names in (
            (RIGHT, "right", ("غَرَائِزُ", "غُرَابٌ", "غَرَابِيلُ", "غَرَامٌ", "غَرُبَ", "غَرْبَلَ", "غَرَّدَ")),
            (LEFT, "left", ("غَرَزَ", "غَرَضٌ", "غَرْغَرَ", "غُرَفٌ", "غَرَفَ", "غَرِقَ")),
        ):
            self.assertTrue(f"assets/data/{file}" in manifest, file)
            batch = read(file)
            self.assertEqual((batch["printed_page"], batch["pdf_page"], batch["print_column"]), (245, 250, col))
            self.assertEqual([x["arabic"] for x in batch["entries"]], list(map(n, names)))
        x = card("entries_level3_03_04.json", "l3u03_025")
        self.assertEqual(x["source_provenance"]["cross_reference"], n("غَرُبَ"))
        self.assertEqual(x["source_provenance"]["printed_page"], 245)
        self.assertTrue(card("entries_bayna_textbook_v1u13_20261209.json", "bayna_textbook_v1u13_021")["book_references"])

    def test_quran_witness_and_next_folio(self):
        crow = card(RIGHT, "bayna_print245_right_20261215_578")
        self.assertEqual(crow["examples_ar"][0], n("فَبَعَثَ اللَّهُ غُرَابًا يَبْحَثُ فِي الْأَرْضِ"))
        sun = card("entries_verbs_nature_20261025.json", "editorial_verbs_nature_20261025_041")
        self.assertEqual(sun["examples_ar"][1], n("وَجَدَهَا تَغْرُبُ فِي عَيْنٍ حَمِئَةٍ"))
        self.assertEqual(sun["example_evidence"][1], "printed_quran_excerpt")
        x = card(LEFT, "bayna_print245_left_20261215_589")
        self.assertEqual(x["source_provenance"]["example_continuation_printed_page"], 246)
        self.assertEqual(x["source_provenance"]["second_quran_reference"], "10:90")
        self.assertTrue(x["examples_ar"][2].endswith(n("آمَنَتْ بِهِ بَنُو إِسْرَائِيلَ")))
        self.assertEqual(x["example_evidence"][1:3], ["printed_quran_excerpt_derived_verb", "printed_quran_excerpt_nominal_derivative"])
