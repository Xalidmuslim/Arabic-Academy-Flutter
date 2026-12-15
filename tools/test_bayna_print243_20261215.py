import json
import unicodedata
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "assets" / "data"
RIGHT = "entries_bayna_print243_right_20261215.json"
LEFT = "entries_bayna_print243_left_20261215.json"


def n(s):
    return unicodedata.normalize("NFC", s)


def read(name):
    return json.loads((DATA / name).read_text())


def card(name, identifier):
    return next(e for e in read(name)["entries"] if e["id"] == identifier)


class Print243(unittest.TestCase):
    def test_inventory_and_printbound_cross_references(self):
        manifest = read("corpus_manifest.json")["files"]
        for file, col, names in (
            (RIGHT, "right", ("غَاصَ", "غَاضَ", "غَاضِبٌ", "غَالَ", "غَالَى", "غَامَ")),
            (LEFT, "left", ("غَانِيَةٌ", "غَبَرَ", "غَبِرَ", "غَبَسٌ", "غَبَشٌ", "غَبَطَ", "غِبْطَةٌ", "غَبَقَ")),
        ):
            self.assertTrue(f"assets/data/{file}" in manifest, file)
            batch = read(file)
            self.assertEqual((batch["printed_page"], batch["pdf_page"], batch["print_column"]), (243, 248, col))
            self.assertEqual([x["arabic"] for x in batch["entries"]], list(map(n, names)))
        self.assertEqual(card(RIGHT, "bayna_print243_right_20261215_550")["source_provenance"]["cross_reference"], n("غَضِبَ"))
        self.assertEqual(card("entries.json","l1u9_036")["source_provenance"]["example_continuation_column"], "left")
        self.assertEqual(card("entries.json","l1u12_026")["source_provenance"]["hadith_reference"], "جامع الترمذي 2450")

    def test_transitivity_and_quote_boundaries(self):
        x = card("entries_bayna_textbook_v3u11_20261210.json", "bayna_textbook_v3u11_038")
        self.assertEqual(x["source_provenance"]["printed_gloss_discrepancy"], n("اشْتَدَّ غَضَبُهُ"))
        self.assertEqual(x["examples_ar"][:2], list(map(n, (
            "لِيَغِيظَ بِهِمُ الْكُفَّارَ", "عَضُّوا عَلَيْكُمُ الْأَنَامِلَ مِنَ الْغَيْظِ",
        ))))
        self.assertIn(n("مُتَعَدٍّ"), x["grammar"][0])
        x = card(LEFT, "bayna_print243_left_20261215_561")
        self.assertEqual(x["source_provenance"]["example_continuation_printed_page"], 244)
        self.assertEqual(x["examples_ar"][0], n("وَكُنْتُ لَا أَغْبِقُ قَبْلَهُمَا مَالًا وَلَا وَلَدًا"))
        self.assertIn(n("أَهْلًا وَلَا مَالًا"), x["usage_note_ar"])
        self.assertEqual(x["example_evidence"][0], "printed_hadith_excerpt_variant_differs_from_compared_sources")
