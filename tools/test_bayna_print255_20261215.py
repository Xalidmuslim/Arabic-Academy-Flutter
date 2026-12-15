import json
import unicodedata
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "assets" / "data"
RIGHT = "entries_bayna_print255_right_20261215.json"
LEFT = "entries_bayna_print255_left_20261215.json"


def n(s):
    return unicodedata.normalize("NFC", s)


def read(name):
    return json.loads((DATA / name).read_text())


def card(name, identifier):
    obj = read(name)
    return next(e for e in (obj["entries"] if isinstance(obj, dict) else obj) if e["id"] == identifier)


class Print255(unittest.TestCase):
    def test_inventory_and_homographs(self):
        manifest = read("corpus_manifest.json")["files"]
        for file, col, names in (
            (RIGHT, "right", ("فِرَارٌ", "فِرَاسَةٌ", "فِرَاشٌ", "فِرَاقٌ", "فَرَّجَ", "فَرَجٌ", "فَرَجَ", "فَرْجٌ")),
            (LEFT, "left", ("فَرِحٌ", "فِرْدَوْسٌ", "فُرْسٌ", "فُرْسَانٌ", "فَرْشٌ", "فَرَشَ", "فُرَشٌ")),
        ):
            self.assertIn(f"assets/data/{file}", manifest)
            batch = read(file)
            self.assertEqual((batch["printed_page"], batch["pdf_page"], batch["print_column"]), (255, 260, col))
            self.assertEqual([x["arabic"] for x in batch["entries"]], list(map(n, names)))
        self.assertEqual(card(LEFT, "bayna_print255_left_20261215_721")["source_provenance"]["cross_reference"], n("فِرَاشٌ"))
        self.assertEqual(card(LEFT, "bayna_print255_left_20261215_723")["source_provenance"]["cross_reference"], n("فُرْشَاةٌ"))
        self.assertEqual(card("entries.json", "l1u12_012")["arabic"], n("فَرَسٌ"))

    def test_report_attribution_and_passive_quran(self):
        x = card(RIGHT, "bayna_print255_right_20261215_710")
        self.assertEqual(x["example_evidence"][1], "printed_hadith_excerpt_gharib_not_authenticated")
        self.assertIn("3127", x["source_provenance"]["hadith_reference"])
        x = card(RIGHT, "bayna_print255_right_20261215_715")
        self.assertEqual(x["examples_ar"][1], n("وَإِذَا السَّمَاءُ فُرِجَتْ"))
        self.assertEqual(x["example_evidence"][1], "printed_quran_full_verse")
        x = card("entries_verbs_social_20261025.json", "editorial_verbs_social_20261025_042")
        self.assertEqual(x["source_provenance"]["print_continuation_column"], "left")
        self.assertEqual(x["source_provenance"]["quran_reference"], "30:4")
