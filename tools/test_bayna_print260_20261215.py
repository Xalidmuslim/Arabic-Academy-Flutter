import json
import unicodedata
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "assets" / "data"
RIGHT = "entries_bayna_print260_right_20261215.json"
LEFT = "entries_bayna_print260_left_20261215.json"


def n(s):
    return unicodedata.normalize("NFC", s)


def read(name):
    return json.loads((DATA / name).read_text())


def card(name, identifier):
    obj = read(name)
    return next(e for e in (obj["entries"] if isinstance(obj, dict) else obj) if e["id"] == identifier)


class Print260(unittest.TestCase):
    def test_inventory_and_conjugation_variants(self):
        manifest = read("corpus_manifest.json")["files"]
        for file, col, names in (
            (RIGHT, "right", ("فَلَاحٌ", "فَلَتَ", "فَلَحَ", "فِلْسٌ", "فُلْفُلٌ", "فَلَقَ")),
            (LEFT, "left", ("فُلْكٌ", "فَمٌ", "فَنَّدَ")),
        ):
            self.assertIn(f"assets/data/{file}", manifest)
            batch = read(file)
            self.assertEqual((batch["printed_page"], batch["pdf_page"], batch["print_column"]), (260, 265, col))
            self.assertEqual([x["arabic"] for x in batch["entries"]], list(map(n, names)))
        x = card(RIGHT, "bayna_print260_right_20261215_755")
        self.assertIn(n("يَفْلِحُ"), x["source_provenance"]["print_vocalization_alternate_note"])
        self.assertIn(n("يَفْلَحُهَا"), x["grammar"][0])
        self.assertEqual(x["example_evidence"][2], "editorial_example_i3rab_reviewed")

    def test_distinct_trajectory_and_ship_quotes(self):
        x = card("entries_advanced_astronomy_20261025.json", "editorial_astronomy_20261025_001")
        self.assertEqual(x["source_provenance"]["print_continuation_column"], "left")
        self.assertEqual(x["source_provenance"]["quran_reference"], "21:33")
        self.assertEqual(x["example_evidence"][1], "printed_quran_full_verse")
        y = card(LEFT, "bayna_print260_left_20261215_759")
        self.assertEqual(y["source_provenance"]["quran_reference"], "31:31")
        self.assertEqual(y["example_evidence"][1], "printed_quran_excerpt")
