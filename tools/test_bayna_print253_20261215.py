import json
import unicodedata
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "assets" / "data"
RIGHT = "entries_bayna_print253_right_20261215.json"
LEFT = "entries_bayna_print253_left_20261215.json"


def n(s):
    return unicodedata.normalize("NFC", s)


def read(name):
    return json.loads((DATA / name).read_text())


def card(name, identifier):
    obj = read(name)
    return next(e for e in (obj["entries"] if isinstance(obj, dict) else obj) if e["id"] == identifier)


class Print253(unittest.TestCase):
    def test_inventory_and_cross_references(self):
        manifest = read("corpus_manifest.json")["files"]
        for file, col, names in (
            (RIGHT, "right", ("فَتِئَ", "فَتَّاكٌ", "فَتَاوَى", "فَتَرَ", "فَتَّشَ")),
            (LEFT, "left", ("فَتَكَ", "فَتَنَ", "فَتًى", "فِتْيَانٌ", "فَجَأَ", "فُجَّارٌ")),
        ):
            self.assertIn(f"assets/data/{file}", manifest)
            batch = read(file)
            self.assertEqual((batch["printed_page"], batch["pdf_page"], batch["print_column"]), (253, 258, col))
            self.assertEqual([x["arabic"] for x in batch["entries"]], list(map(n, names)))
        self.assertEqual(card(LEFT, "bayna_print253_left_20261215_691")["source_provenance"]["cross_reference"], n("فَتًى"))
        self.assertEqual(card(LEFT, "bayna_print253_left_20261215_693")["source_provenance"]["cross_reference"], n("فَاجِرٌ"))

    def test_quotes_and_exact_accusative_print_form(self):
        x = card(RIGHT, "bayna_print253_right_20261215_683")
        self.assertEqual(x["source_provenance"]["quran_reference"], "12:85")
        self.assertEqual(x["examples_ar"][1], n("قَالُوا تَاللَّهِ تَفْتَأُ تَذْكُرُ يُوسُفَ"))
        x = card("entries_bayna_textbook_v3u16_20261208.json", "bayna_textbook_v3u16_043")
        self.assertEqual(x["arabic"], n("فَجْأَةٌ"))
        self.assertEqual(x["source_provenance"]["printed_headword"], n("فَجْأَةً"))
        self.assertTrue(x["book_references"])
        x = card("entries_bayna_textbook_v3u01_20261210.json", "bayna_textbook_v3u01_023")
        self.assertEqual(x["source_provenance"]["quran_reference"], "8:25")
        self.assertEqual(x["example_evidence"][1:3], ["printed_supplication_no_hadith_attribution", "printed_quran_excerpt"])
        x = card("entries_level3_01_02.json", "l3u02_014")
        self.assertEqual(x["source_provenance"]["quran_reference"], "97:5")
        self.assertEqual(x["example_evidence"][1], "printed_quran_full_verse")
