import json
import unicodedata
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "assets" / "data"
RIGHT = "entries_bayna_print249_right_20261215.json"
LEFT = "entries_bayna_print249_left_20261215.json"


def n(s):
    return unicodedata.normalize("NFC", s)


def read(name):
    return json.loads((DATA / name).read_text())


def card(name, identifier):
    return next(e for e in read(name)["entries"] if e["id"] == identifier)


class Print249(unittest.TestCase):
    def test_inventory_and_plural_cross_references(self):
        manifest = read("corpus_manifest.json")["files"]
        for file, col, names in (
            (RIGHT, "right", ("غَلِيلٌ", "غَمَّ", "غَمٌّ", "غِمَارٌ", "غَمَامٌ", "غَمَامَةٌ", "غَمَدَ", "غَمْرَةٌ")),
            (LEFT, "left", ("غَمَزَ", "غَمَسَ", "غَمَضَ", "غَمَطَ", "غَمْغَمَ", "غُمُومٌ", "غَنَائِمُ", "غُنَّةٌ", "غَنِجَ", "غَنِمَ")),
        ):
            self.assertTrue(f"assets/data/{file}" in manifest, file)
            batch = read(file)
            self.assertEqual((batch["printed_page"], batch["pdf_page"], batch["print_column"]), (249, 254, col))
            self.assertEqual([x["arabic"] for x in batch["entries"]], list(map(n, names)))
        self.assertEqual(card(LEFT,"bayna_print249_left_20261215_644")["source_provenance"]["cross_reference"], n("غَنِيمَةٌ"))
        self.assertEqual(card(RIGHT,"bayna_print249_right_20261215_634")["source_provenance"]["cross_reference"], n("غَمَامَةٌ"))

    def test_citations_continuation_and_spelling(self):
        grief = card(RIGHT, "bayna_print249_right_20261215_632")
        self.assertEqual(grief["source_provenance"]["hadith_reference"], "صحيح البخاري 5641، 5642")
        self.assertEqual(grief["examples_ar"][2], n("فَأَثَابَكُمْ غَمًّا بِغَمٍّ"))
        x = card("entries_level3_09_10.json","l3u10_014")
        self.assertEqual(x["source_provenance"]["example_continuation_printed_page"], 250)
        self.assertEqual(x["examples_ar"][1], n("وَمِنَ الْبَقَرِ وَالْغَنَمِ حَرَّمْنَا عَلَيْهِمْ شُحُومَهُمَا"))
        self.assertTrue(x["book_references"])
        x = card(LEFT, "bayna_print249_left_20261215_645")
        self.assertIn(n("الْخَيْشُومِ"), x["meaning_ar"])
        self.assertIn(n("إِدْغَامٌ بِغُنَّةٍ"), x["examples_ar"][0])
