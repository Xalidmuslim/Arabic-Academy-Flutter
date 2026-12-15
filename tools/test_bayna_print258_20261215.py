import json
import unicodedata
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "assets" / "data"
RIGHT = "entries_bayna_print258_right_20261215.json"
LEFT = "entries_bayna_print258_left_20261215.json"


def n(s):
    return unicodedata.normalize("NFC", s)


def read(name):
    return json.loads((DATA / name).read_text())


def card(name, identifier):
    obj = read(name)
    return next(e for e in (obj["entries"] if isinstance(obj, dict) else obj) if e["id"] == identifier)


class Print258(unittest.TestCase):
    def test_inventory_and_sense_boundaries(self):
        manifest = read("corpus_manifest.json")["files"]
        for file, col, names in (
            (RIGHT, "right", ("فَصِيحٌ", "فَضَائِيَّاتٌ", "فِضَّةٌ", "فَضَحَ")),
            (LEFT, "left", ("فَضْلَةٌ", "فُضُولٌ", "فَطَرَ", "فَطَّرَ", "فَطَمَ", "فَطِنٌ", "فَطِنَ")),
        ):
            self.assertIn(f"assets/data/{file}", manifest)
            batch = read(file)
            self.assertEqual((batch["printed_page"], batch["pdf_page"], batch["print_column"]), (258, 263, col))
            self.assertEqual([x["arabic"] for x in batch["entries"]], list(map(n, names)))
        x = card("entries.json", "l1u10_003")
        self.assertEqual(x["source_provenance"]["printed_headword"], n("فَصْلٌ"))
        self.assertIn(n("فَصْلٌ دِرَاسِيٌّ"), x["collocations"])

    def test_quotes_and_exact_hadith_boundary(self):
        x = card("entries_bayna_textbook_v3u07_20261210.json", "bayna_textbook_v3u07_028")
        self.assertEqual(x["source_provenance"]["hadith_reference"], "صحيح البخاري 1385")
        self.assertEqual(x["source_provenance"]["quran_reference"], "30:30")
        self.assertEqual(x["example_evidence"][1:3], ["printed_hadith_excerpt", "printed_quran_excerpt"])
        x = card(RIGHT, "bayna_print258_right_20261215_741")
        self.assertEqual(x["example_evidence"][1], "printed_quran_full_verse")
        self.assertEqual(x["source_provenance"]["quran_reference"], "15:68")
        x = card("entries.json", "l1u3_009")
        self.assertEqual(x["example_evidence"][1], "printed_quran_shared_excerpt")
        self.assertIn("62:4", x["source_provenance"]["parallel_quran_references"])
