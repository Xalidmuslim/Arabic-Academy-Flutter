import json
from pathlib import Path
import unicodedata as U
import unittest

D = Path(__file__).resolve().parents[1] / "assets/data"


class PrintedPage66OpeningTest(unittest.TestCase):
    def test_exact_print_forms_and_separated_examples(self):
        manifest = json.loads((D / "corpus_manifest.json").read_text())
        name = "entries_bayna_print66_20261212.json"
        self.assertIn("assets/data/" + name, manifest["files"])
        verb, source, incense = json.loads((D / name).read_text())["entries"][:3]
        adj = next(e for e in json.loads((D / "entries_adjectives_character_20261025.json").read_text())["entries"]
                   if e["id"] == "ind_adjective_character_20261025_074")
        for e, h, count in zip((verb, source, incense, adj), ("بَخِلَ", "بُخْل", "بَخُورٌ", "بَخِيلٌ"), (2, 0, 1, 1)):
            with self.subTest(headword=h):
                p = e["source_provenance"]
                self.assertEqual((p["printed_page"], p["pdf_page"], p["printed_headword"]), (66, 70, h))
                self.assertEqual(e["example_evidence"].count("printed_source_example"), count)
                self.assertEqual(len(e["example_evidence"]), len(e["examples_ar"]))
        self.assertEqual(source["source_provenance"]["cross_reference"], "بَخِلَ")
        self.assertEqual(verb["examples_ar"][1], U.normalize("NFC", "وَمَنْ يَبْخَلْ فَإِنَّمَا يَبْخَلُ عَنْ نَفْسِهِ."))
        self.assertIn("كَرِيمٌ", adj["antonyms"])
