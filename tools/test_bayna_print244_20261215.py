import json
import unicodedata
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "assets" / "data"
RIGHT = "entries_bayna_print244_right_20261215.json"
LEFT = "entries_bayna_print244_left_20261215.json"


def n(s):
    return unicodedata.normalize("NFC", s)


def read(name):
    return json.loads((DATA / name).read_text())


def card(name, identifier):
    return next(e for e in read(name)["entries"] if e["id"] == identifier)


class Print244(unittest.TestCase):
    def test_inventory_and_near_homographs(self):
        manifest = read("corpus_manifest.json")["files"]
        for file, col, names in (
            (RIGHT, "right", ("غَبَنَ", "غَبُوقٌ", "غَبِيٌّ", "غُثَاءٌ", "غَدَا", "غَدَاةٌ")),
            (LEFT, "left", ("غُدَدٌ", "غَدَرَ", "غُدْرَانٌ", "غَدِقَ", "غَذَّى", "غَدِيرٌ", "غَرَّ", "غَرَا", "غِرَاءٌ")),
        ):
            self.assertTrue(f"assets/data/{file}" in manifest, file)
            batch = read(file)
            self.assertEqual((batch["printed_page"], batch["pdf_page"], batch["print_column"]), (244, 249, col))
            self.assertEqual([x["arabic"] for x in batch["entries"]], list(map(n, names)))
        gl = card(RIGHT, "bayna_print244_right_20261215_563")
        self.assertEqual(gl["source_provenance"]["cross_reference"], n("غَبَقَ"))
        dt = card("entries.json", "l1u10_022")
        self.assertEqual(dt["arabic"], n("غَدًا"))
        self.assertEqual(dt["source_provenance"]["printed_headword"], n("غَدٌ"))
        self.assertTrue(dt["book_references"])
        f = card("entries_daily_food_20261025.json", "editorial_daily_food_20261025_066")
        self.assertTrue(f["book_references"])
        self.assertTrue(f["sources"][-1].endswith("/غذو"))
        self.assertEqual(card(LEFT, "bayna_print244_left_20261215_572")["source_provenance"]["printed_masdar_note"], n("غِذَاءً، مَصْدَرُ غَذَا، وَمَصْدَرُ غَذَّى تَغْذِيَةٌ."))

    def test_citation_boundaries_and_reported_speech(self):
        x = card(RIGHT, "bayna_print244_right_20261215_565")
        self.assertEqual(x["source_provenance"]["hadith_reference"], "سنن أبي داود 4297")
        self.assertEqual(x["examples_ar"][:2], list(map(n, ("وَلَكِنَّكُمْ غُثَاءٌ كَغُثَاءِ السَّيْلِ", "فَجَعَلَهُ غُثَاءً أَحْوَى"))))
        self.assertEqual(x["example_evidence"][1], "printed_quran_full_verse")
        self.assertEqual(card(RIGHT,"bayna_print244_right_20261215_567")["source_provenance"]["parallel_quran_references"], ["6:52", "18:28"])
        self.assertEqual(card(LEFT,"bayna_print244_left_20261215_574")["example_evidence"][0], "printed_quran_excerpt_reported_speech")
