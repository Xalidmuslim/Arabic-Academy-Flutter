import json
import unicodedata
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "assets" / "data"
RIGHT = "entries_bayna_print252_right_20261215.json"
LEFT = "entries_bayna_print252_left_20261215.json"


def n(s):
    return unicodedata.normalize("NFC", s)


def read(name):
    return json.loads((DATA / name).read_text())


def card(name, identifier):
    obj = read(name)
    return next(e for e in (obj["entries"] if isinstance(obj, dict) else obj) if e["id"] == identifier)


class Print252(unittest.TestCase):
    def test_inventory_and_verified_existing_ids(self):
        manifest = read("corpus_manifest.json")["files"]
        for file, col, names in (
            (RIGHT, "right", ("فَاخَرَ", "فَارَ", "فَارِسِيٌّ", "فَارِغٌ", "فَارَقَ", "فَارُوقٌ")),
            (LEFT, "left", ("فَاسِدٌ", "فَاسِقٌ", "فَاصُولِيَا", "فَاكِهَانِيٌّ")),
        ):
            self.assertIn(f"assets/data/{file}", manifest)
            batch = read(file)
            self.assertEqual((batch["printed_page"], batch["pdf_page"], batch["print_column"]), (252, 257, col))
            self.assertEqual([x["arabic"] for x in batch["entries"]], list(map(n, names)))
        x = card(LEFT, "bayna_print252_left_20261215_681")
        self.assertIn(n("فَاصُولِيَاءُ"), x["synonyms"])
        y = card("entries_nouns_sports_recreation_20261026.json", "editorial_sports_20261026_166")
        self.assertIn(n("فُرْسَانٌ"), y["grammar"][0])

    def test_quotes_across_columns_and_verse_boundaries(self):
        x = card("entries.json", "l2u02_029")
        self.assertEqual(x["source_provenance"]["print_continuation_column"], "left")
        self.assertEqual(x["source_provenance"]["quran_reference"], "3:185")
        self.assertEqual(x["example_evidence"][1], "printed_quran_excerpt")
        x = card("entries.json", "l1u5_012")
        self.assertEqual(x["source_provenance"]["quran_reference"], "36:57")
        self.assertEqual(x["source_provenance"]["second_quran_reference"], "43:73")
        self.assertEqual(x["example_evidence"][1:3], ["printed_quran_full_verse", "printed_quran_excerpt"])
        x = card(RIGHT, "bayna_print252_right_20261215_674")
        self.assertEqual(x["source_provenance"]["quran_reference"], "11:40")
        self.assertEqual(x["example_evidence"][2], "printed_quran_full_verse")
