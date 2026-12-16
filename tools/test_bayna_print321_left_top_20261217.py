import json
import unicodedata
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "assets" / "data"
N = lambda s: unicodedata.normalize("NFC", s)

class PrintedPage321LeftTop(unittest.TestCase):
    def test_printed_plural_headings_keep_exact_cross_references(self):
        name = "entries_bayna_print321_left_top_20261217.json"
        m = json.loads((DATA / "corpus_manifest.json").read_text())
        self.assertIn(f"assets/data/{name}", m["files"])
        rows = json.loads((DATA / name).read_text())["entries"]
        self.assertEqual([(x["arabic"], x["source_provenance"]["cross_reference"]) for x in rows[:3]],
                         [(N("مَصَاحِفُ"), N("مُصْحَفٌ")), (N("مَصَادِرُ"), N("مَصْدَرٌ")), (N("مَصَارِعُ"), N("مَصْرَعٌ"))])
        self.assertTrue(all(x["example_evidence"] == ["editorial_example_i3rab_reviewed"] for x in rows[:3]))

    def test_wrestling_example_is_printed_and_not_a_cross_reference(self):
        x = json.loads((DATA / "entries_bayna_print321_left_top_20261217.json").read_text())["entries"][3]
        self.assertEqual(x["arabic"], "مُصَارَعَةٌ")
        self.assertEqual(x["examples_ar"], [N("هَلْ تُشَاهِدُ الْمُصَارَعَةَ الْحُرَّةَ فِي التِّلْفَازِ؟")])
        self.assertEqual(x["example_evidence"], ["printed_source_example"])
        self.assertEqual(x["source_provenance"]["pdf_page"], 324)
