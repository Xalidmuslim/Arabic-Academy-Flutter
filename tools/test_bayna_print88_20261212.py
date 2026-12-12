import json
from pathlib import Path
import unittest
from unicodedata import normalize

D = Path(__file__).resolve().parents[1] / "assets/data"

def N(text):
    return normalize("NFC", text)

def get(file, ident):
    return next(row for row in json.loads((D / file).read_text())["entries"] if row["id"] == ident)

class Printed88Test(unittest.TestCase):
    def test_right_opening_preserves_the_printed_boundary_and_open_textbook_link(self):
        complement = get("entries_bayna_print88_20261212.json", "bayna_print88_20261212_001")
        endure = get("entries_bayna_print88_20261212.json", "bayna_print88_20261212_002")
        arrogant = get("entries_bayna_print88_20261212.json", "bayna_print88_20261212_003")
        enlarge = get("entries_advanced_astronomy_20261025.json", "editorial_astronomy_20261025_032")
        for r in [complement, endure, arrogant, enlarge]:
            self.assertEqual((r["source_provenance"]["printed_page"], r["source_provenance"]["pdf_page"]), (88, 92))
        self.assertEqual(complement["example_evidence"], ["printed_source_example"] * 2)
        self.assertEqual(endure["example_evidence"], ["printed_source_example"] * 2)
        self.assertEqual(arrogant["examples_ar"][0], N("سَأَصْرِفُ عَنْ آيَاتِيَ الَّذِينَ يَتَكَبَّرُونَ فِي الْأَرْضِ بِغَيْرِ الْحَقِّ"))
        self.assertEqual(arrogant["source_provenance"]["quran_reference"], "7:146")
        self.assertEqual(enlarge["source_provenance"]["cross_reference"], N("كَبَّرَ"))
        self.assertTrue(enlarge["book_references"])
        self.assertNotIn("printed_lesson_page", enlarge["book_references"][0])
        self.assertNotIn("printed_source_example", enlarge["example_evidence"])

    def test_runtime_corpus_includes_page_88(self):
        manifest = json.loads((D / "corpus_manifest.json").read_text())
        self.assertIn("assets/data/entries_bayna_print88_20261212.json", manifest["files"])
