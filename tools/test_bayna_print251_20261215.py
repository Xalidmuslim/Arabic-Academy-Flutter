import json
import unicodedata
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "assets" / "data"
RIGHT = "entries_bayna_print251_right_20261215.json"
LEFT = "entries_bayna_print251_left_20261215.json"


def n(s):
    return unicodedata.normalize("NFC", s)


def read(name):
    return json.loads((DATA / name).read_text())


def card(name, identifier):
    return next(e for e in read(name)["entries"] if e["id"] == identifier)


class Print251(unittest.TestCase):
    def test_inventory_and_verified_existing_ids(self):
        manifest = read("corpus_manifest.json")["files"]
        for file, col, names in (
            (RIGHT, "right", ("فُؤَادٌ", "فَأْرٌ", "فَأْسٌ", "فَائِتٌ")),
            (LEFT, "left", ("فَاتَ", "فَاجَأَ", "فَاجِرٌ", "فَاجِعَةٌ", "فَاحَ", "فَاحِشَةٌ")),
        ):
            self.assertIn(f"assets/data/{file}", manifest)
            batch = read(file)
            self.assertEqual((batch["printed_page"], batch["pdf_page"], batch["print_column"]), (251, 256, col))
            self.assertEqual([x["arabic"] for x in batch["entries"]], list(map(n, names)))
        group = card("entries_level3_09_10.json", "l3u09_011")
        self.assertTrue(group["book_references"])
        self.assertIn(n("فِئُونَ"), group["grammar"][0])
        bill = card("entries_nouns_commerce_20261025.json", "ind_noun_commerce_20261026_058")
        self.assertIn(n("فَوَاتِيرُ"), bill["grammar"][0])
        self.assertIn("https://thahabi.org/book/9275/read/141", bill["sources"])

    def test_continuations_and_distinct_citations(self):
        x = card("entries_level2_07_08.json", "l2u08_006")
        self.assertEqual(x["source_provenance"]["print_continuation_column"], "left")
        self.assertEqual(x["source_provenance"]["quran_reference"], "23:111")
        self.assertEqual(x["example_evidence"][3], "printed_quran_full_verse")
        y = card(LEFT, "bayna_print251_left_20261215_672")
        self.assertEqual(y["source_provenance"]["example_continuation_pdf_page"], 257)
        self.assertEqual(y["source_provenance"]["second_quran_reference"], "7:33")
        self.assertEqual(y["example_evidence"][1:3], ["printed_quran_full_verse", "printed_quran_excerpt"])
