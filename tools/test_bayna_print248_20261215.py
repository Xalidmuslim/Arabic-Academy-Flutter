import json
import unicodedata
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "assets" / "data"
RIGHT = "entries_bayna_print248_right_20261215.json"
LEFT = "entries_bayna_print248_left_20261215.json"


def n(s):
    return unicodedata.normalize("NFC", s)


def read(name):
    return json.loads((DATA / name).read_text())


def card(name, identifier):
    return next(e for e in read(name)["entries"] if e["id"] == identifier)


class Print248(unittest.TestCase):
    def test_inventory_and_homographs(self):
        manifest = read("corpus_manifest.json")["files"]
        for file, col, names in (
            (RIGHT, "right", ("غُفْلٌ", "غَفْوَةٌ", "غُلٌّ", "غَلَّ", "غَلَا", "غَلَاءٌ")),
            (LEFT, "left", ("غُلَامٌ", "غَلَّايَةٌ", "غَلَسٌ", "غَلِطَ", "غَلَطٌ", "غَلُظَ", "غَلَفَ", "غَلَقَ", "غِلْمَانٌ")),
        ):
            self.assertTrue(f"assets/data/{file}" in manifest, file)
            batch = read(file)
            self.assertEqual((batch["printed_page"], batch["pdf_page"], batch["print_column"]), (248, 253, col))
            self.assertEqual([x["arabic"] for x in batch["entries"]], list(map(n, names)))
        x = card(RIGHT, "bayna_print248_right_20261215_619")
        y = card("entries_verbs_nature_20261025.json", "editorial_verbs_nature_20261025_032")
        self.assertEqual((x["arabic"], y["arabic"]), (n("غَلَا"), n("غَلَى")))
        self.assertNotEqual(x["sources"][0], y["sources"][0])
        self.assertEqual(card(LEFT, "bayna_print248_left_20261215_629")["source_provenance"]["cross_reference"], n("غُلَامٌ"))

    def test_derived_form_and_quran_boundaries(self):
        x = card(LEFT, "bayna_print248_left_20261215_626")
        self.assertEqual(x["source_provenance"]["parallel_quran_references"], ["9:73", "66:9"])
        self.assertEqual(x["examples_ar"][1], n("وَاغْلُظْ عَلَيْهِمْ"))
        close = card(LEFT, "bayna_print248_left_20261215_628")
        self.assertEqual(close["example_evidence"][1], "printed_quran_excerpt_derived_verb")
        self.assertEqual(close["examples_ar"][1], n("وَغَلَّقَتِ الْأَبْوَابَ وَقَالَتْ هَيْتَ لَكَ"))
        neglect = card("entries_bayna_textbook_v3u12_20261210.json", "bayna_textbook_v3u12_039")
        self.assertEqual(neglect["source_provenance"]["second_quran_reference"], "28:15")
        self.assertTrue(neglect["book_references"])
