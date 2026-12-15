import json
import unicodedata
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "assets" / "data"
RIGHT = "entries_bayna_print256_right_20261215.json"
LEFT = "entries_bayna_print256_left_20261215.json"


def n(s):
    return unicodedata.normalize("NFC", s)


def read(name):
    return json.loads((DATA / name).read_text())


def card(name, identifier):
    obj = read(name)
    return next(e for e in (obj["entries"] if isinstance(obj, dict) else obj) if e["id"] == identifier)


class Print256(unittest.TestCase):
    def test_inventory_and_homographs(self):
        manifest = read("corpus_manifest.json")["files"]
        for file, col, names in (
            (RIGHT, "right", ("فَرَّطَ", "فَرَغَ", "فَرَّغَ")),
            (LEFT, "left", ("فُرْقَانٌ", "فَرَكَ", "فَرَمَ", "فَرْوَةٌ")),
        ):
            self.assertIn(f"assets/data/{file}", manifest)
            batch = read(file)
            self.assertEqual((batch["printed_page"], batch["pdf_page"], batch["print_column"]), (256, 261, col))
            self.assertEqual([x["arabic"] for x in batch["entries"]], list(map(n, names)))
        x = card("entries_bayna_textbook_v2u09_20261210.json", "bayna_textbook_v2u09_047")
        self.assertTrue(x["book_references"])
        self.assertEqual(x["source_provenance"]["printed_headword"], n("فَرَضَ"))
        y = card("entries_level3_03_04.json", "l3u04_025")
        self.assertEqual(y["source_provenance"]["printed_headword"], n("فَرْضٌ"))

    def test_quote_boundaries_versus_printed_exhortation(self):
        x = card("entries_verbs_home_20261025.json", "editorial_verbs_home_20261025_070")
        self.assertEqual(x["examples_ar"][0], n("فُرِّقَتِ الْجَوَائِزُ عَلَى الْمُمْتَازِينَ."))
        x = card(LEFT, "bayna_print256_left_20261215_727")
        self.assertEqual(x["example_evidence"], ["printed_quran_excerpt", "printed_quran_full_verse", "printed_quran_excerpt"])
        self.assertEqual(x["source_provenance"]["third_quran_reference"], "8:41")
        x = card("entries_bayna_textbook_v1u12_20261209.json", "bayna_textbook_v1u12_026")
        self.assertEqual(x["source_provenance"]["example_continuation_pdf_page"], 262)
        self.assertNotIn("hadith_reference", x["source_provenance"])
        self.assertEqual(x["example_evidence"][1], "printed_source_example")
