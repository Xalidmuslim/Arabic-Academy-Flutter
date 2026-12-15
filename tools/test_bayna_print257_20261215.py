import json
import unicodedata
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "assets" / "data"
RIGHT = "entries_bayna_print257_right_20261215.json"
LEFT = "entries_bayna_print257_left_20261215.json"


def n(s):
    return unicodedata.normalize("NFC", s)


def read(name):
    return json.loads((DATA / name).read_text())


def card(name, identifier):
    obj = read(name)
    return next(e for e in (obj["entries"] if isinstance(obj, dict) else obj) if e["id"] == identifier)


class Print257(unittest.TestCase):
    def test_inventory_and_passive_termination(self):
        manifest = read("corpus_manifest.json")["files"]
        for file, col, names in (
            (RIGHT, "right", ("فَزِعَ", "فُسْتَانٌ", "فَسَخَ")),
            (LEFT, "left", ("فَسَدَ", "فَسَقَ", "فَشَلٌ", "فَصَلَ")),
        ):
            self.assertIn(f"assets/data/{file}", manifest)
            batch = read(file)
            self.assertEqual((batch["printed_page"], batch["pdf_page"], batch["print_column"]), (257, 262, col))
            self.assertEqual([x["arabic"] for x in batch["entries"]], list(map(n, names)))
        x = card(RIGHT, "bayna_print257_right_20261215_733")
        self.assertEqual(x["source_provenance"]["print_continuation_column"], "left")
        x = card(LEFT, "bayna_print257_left_20261215_737")
        self.assertEqual(x["examples_ar"][1], n("فُصِلَ الْمُوَظَّفُ مِنَ الْعَمَلِ لِإِهْمَالِهِ."))

    def test_attribution_and_distinct_senses(self):
        x = card("entries_level2_11_12.json", "l2u11_027")
        self.assertEqual(x["example_evidence"][2], "printed_hadith_excerpt_no_authenticity_claim")
        self.assertEqual(x["source_provenance"]["quran_reference"], "2:236")
        self.assertEqual(x["example_evidence"][3], "printed_quran_excerpt")
        x = card("entries_bayna_textbook_v3u11_20261210.json", "bayna_textbook_v3u11_040")
        self.assertEqual(x["source_provenance"]["quran_reference"], "8:46")
        self.assertIn(n("ضَعْفُ الْعَزْمِ"), x["usage_note_ar"])
        x = card("entries_verbs_learning_20261025.json", "editorial_verbs_learning_20261025_020")
        self.assertEqual(x["example_evidence"][2], "printed_quran_full_verse")
