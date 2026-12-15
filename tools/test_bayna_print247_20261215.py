import json
import unicodedata
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "assets" / "data"
RIGHT = "entries_bayna_print247_right_20261215.json"
LEFT = "entries_bayna_print247_left_20261215.json"


def n(s):
    return unicodedata.normalize("NFC", s)


def read(name):
    return json.loads((DATA / name).read_text())


def card(name, identifier):
    return next(e for e in read(name)["entries"] if e["id"] == identifier)


class Print247(unittest.TestCase):
    def test_inventory_and_sense_boundaries(self):
        manifest = read("corpus_manifest.json")["files"]
        for file, col, names in (
            (RIGHT, "right", ("غِشَاءٌ", "غَشِيَ", "غَشْيَةٌ", "غَصَّ", "غَصَبَ", "غُصُونٌ", "غَضَّ", "غَضٌّ", "غَضَاضَةٌ")),
            (LEFT, "left", ("غَضَنْفَرٌ", "غُضُونٌ", "غَطَّ", "غَطَسَ")),
        ):
            self.assertTrue(f"assets/data/{file}" in manifest, file)
            batch = read(file)
            self.assertEqual((batch["printed_page"], batch["pdf_page"], batch["print_column"]), (247, 252, col))
            self.assertEqual([x["arabic"] for x in batch["entries"]], list(map(n, names)))
        x = card(RIGHT, "bayna_print247_right_20261215_608")
        self.assertEqual(x["source_provenance"]["second_quran_reference"], "31:19")
        self.assertEqual(x["examples_ar"][1], n("وَاغْضُضْ مِنْ صَوْتِكَ"))
        self.assertIn(n("يَغِطُّ غَطِيطًا"), card(LEFT, "bayna_print247_left_20261215_613")["grammar"][0])

    def test_citations_and_non_advisory_example(self):
        x = card(RIGHT, "bayna_print247_right_20261215_605")
        self.assertEqual(x["example_evidence"][1], "editorial_example_i3rab_reviewed")
        self.assertEqual(x["examples_ar"][1], n("غَصَّ الطِّفْلُ بِاللُّقْمَةِ الْكَبِيرَةِ."))
        self.assertNotIn(n("فَشَرِبَ الْمَاءَ"), " ".join(x["examples_ar"]))
        self.assertEqual(x["examples_ar"][0], n("وَطَعَامًا ذَا غُصَّةٍ وَعَذَابًا أَلِيمًا"))
        y = card("entries_bayna_textbook_v4u12_20261212.json", "bayna_textbook_v4u12_044")
        self.assertEqual(y["source_provenance"]["hadith_reference"], "صحيح مسلم 101")
        self.assertTrue(y["book_references"])
