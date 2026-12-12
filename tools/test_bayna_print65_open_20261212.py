import json
from pathlib import Path
import unicodedata as U
import unittest

D = Path(__file__).resolve().parents[1] / "assets/data"
N = lambda s: U.normalize("NFC", s)


class PrintedPage65OpeningTest(unittest.TestCase):
    def test_opening_uses_existing_verb_and_separates_book_examples(self):
        manifest = json.loads((D / "corpus_manifest.json").read_text())
        name = "entries_bayna_print65_20261212.json"
        self.assertIn("assets/data/" + name, manifest["files"])
        plant, = json.loads((D / name).read_text())["entries"]
        v = next(e for e in json.loads((D / "entries_bayna_textbook_v4u12_20261212.json").read_text())["entries"]
                 if e["id"] == "bayna_textbook_v4u12_012")
        for e, h, count in ((v, "بَالَى", 2), (plant, "بَامِيَة", 0)):
            p = e["source_provenance"]
            self.assertEqual((p["printed_page"], p["pdf_page"], p["printed_headword"]), (65, 69, N(h)))
            self.assertEqual(e["example_evidence"].count("printed_source_example"), count)
            self.assertEqual(len(e["example_evidence"]), len(e["examples_ar"]))
        self.assertEqual(v["book_references"][0]["printed_lesson_page"], 301)
        self.assertIn(N("لَا يُشْتَرَطُ النَّفْيُ"), v["usage_note_ar"])
