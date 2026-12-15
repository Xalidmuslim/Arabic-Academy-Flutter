import json
import unicodedata
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "assets" / "data"
RIGHT = "entries_bayna_print259_right_20261215.json"
LEFT = "entries_bayna_print259_left_20261215.json"


def n(s):
    return unicodedata.normalize("NFC", s)


def read(name):
    return json.loads((DATA / name).read_text())


def card(name, identifier):
    obj = read(name)
    return next(e for e in (obj["entries"] if isinstance(obj, dict) else obj) if e["id"] == identifier)


class Print259(unittest.TestCase):
    def test_inventory_and_parallel_vocalizations(self):
        manifest = read("corpus_manifest.json")["files"]
        for file, col, names in (
            (RIGHT, "right", ("فَقَأَ",)),
            (LEFT, "left", ("فَقِهَ", "فَكَّ", "فَلَاةٌ")),
        ):
            self.assertIn(f"assets/data/{file}", manifest)
            batch = read(file)
            self.assertEqual((batch["printed_page"], batch["pdf_page"], batch["print_column"]), (259, 264, col))
            self.assertEqual([x["arabic"] for x in batch["entries"]], list(map(n, names)))
        x = card("entries_editorial_health_anatomy_20261027.json", "editorial_health_anatomy_20261027_095")
        self.assertEqual(x["arabic"], n("فَقَرَةٌ"))
        self.assertEqual(x["source_provenance"]["printed_headword"], n("فَقْرَةٌ"))
        y = card("entries_level3_01_02.json", "l3u01_018")
        self.assertEqual(y["source_provenance"]["printed_headword"], n("فِقْرَةٌ"))

    def test_exact_quote_boundaries(self):
        x = card(LEFT, "bayna_print259_left_20261215_750")
        self.assertEqual(x["example_evidence"][1], "printed_hadith_excerpt_derived_verb")
        self.assertEqual(x["source_provenance"]["hadith_reference"], "صحيح البخاري 71؛ صَدْرُ الْحَدِيثِ")
        x = card("entries_nouns_community_20261025.json", "ind_noun_community_20261026_037")
        self.assertEqual(x["example_evidence"][0], "printed_supplication_distinct_from_cited_hadith_wording")
        x = card("entries.json", "l1u16_002")
        self.assertEqual(x["source_provenance"]["quran_reference"], "9:60")
        self.assertEqual(x["example_evidence"][1], "printed_quran_excerpt")
