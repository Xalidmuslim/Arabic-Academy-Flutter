import json
import unicodedata
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "assets" / "data"
RIGHT = "entries_bayna_print242_right_20261215.json"
LEFT = "entries_bayna_print242_left_20261215.json"


def n(s):
    return unicodedata.normalize("NFC", s)


def read(name):
    return json.loads((DATA / name).read_text())


def card(name, identifier):
    return next(e for e in read(name)["entries"] if e["id"] == identifier)


class Print242(unittest.TestCase):
    def test_inventory_and_print_homographs(self):
        manifest = read("corpus_manifest.json")["files"]
        for file, col, names in (
            (RIGHT, "right", ("غَاثَ",)),
            (LEFT, "left", ("غَارٌ", "غَارَ", "غَارَةٌ", "غَارِمٌ")),
        ):
            self.assertTrue(f"assets/data/{file}" in manifest, file)
            batch = read(file)
            self.assertEqual((batch["printed_page"], batch["pdf_page"], batch["print_column"]), (242, 247, col))
            self.assertEqual([x["arabic"] for x in batch["entries"]], list(map(n, names)))
        water = card(LEFT, "bayna_print242_left_20261215_545")
        self.assertEqual(water["source_provenance"]["root_by_printed_sense"], {"1": "غير", "2": "غور"})
        self.assertTrue(water["examples_ar"][2].endswith(n("بِمَاءٍ مَعِينٍ")))
        self.assertEqual(water["example_evidence"][2], "printed_quran_full_verse_nominal_derivative")

    def test_citations_and_reused_legacy_identifiers(self):
        entry = card("entries_bayna_textbook_v3u02_20261210.json", "bayna_textbook_v3u02_026")
        self.assertEqual(entry["source_provenance"]["parallel_quran_references"], ["4:43", "5:6"])
        self.assertEqual(entry["examples_ar"][1], n("أَوْ جَاءَ أَحَدٌ مِنْكُمْ مِنَ الْغَائِطِ"))
        self.assertTrue(entry["book_references"])
        gas = card("entries_level2_15_16.json", "l2u15_013")
        self.assertIn(n("لَا يَثْبُتُ لَهَا شَكْلٌ أَوْ حَجْمٌ"), gas["meaning_ar"])
        self.assertIn("https://science.nasa.gov/earth/facts/", gas["sources"])
        self.assertEqual(gas["examples_ar"][0], n("اِرْتَفَعَ سِعْرُ الْغَازِ هَذِهِ الْأَيَّامَ."))
        self.assertEqual(gas["source_provenance"]["example_continuation_printed_page"], 243)
        self.assertEqual(gas["example_evidence"][0], "printed_source_example_continues_next_page")

