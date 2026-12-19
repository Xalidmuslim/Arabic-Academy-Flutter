import json
import unittest
from pathlib import Path
import unicodedata


class Topic1ExerciseWitnessTests(unittest.TestCase):
    def test_inventory_preserves_print_roles_and_counts(self):
        rows = json.loads(Path(
            "docs/TEXTBOOK_TOPIC1_EXERCISE_WITNESSES.json").read_text())
        self.assertEqual(rows["scope"], "exercise_witnesses_only")
        pages = {p["printed_page"]: p for p in rows["pages"]}
        self.assertEqual([p["pdf_page"] for p in pages.values()], [36, 45, 46, 47, 48])
        phon = pages[14]["sections"]
        groups = phon[1]["groups"]
        self.assertEqual([g["position"] for g in groups], ["initial", "medial", "final"])
        self.assertEqual([len(g["pairs"]) for g in groups], [5, 5, 5])
        self.assertEqual(phon[1]["letter_order"], ["خ", "ك"])
        for g in groups:
            for kh, kaf in g["pairs"]:
                self.assertIn("خ", kh)
                self.assertIn("ك", kaf)
        self.assertEqual(len(phon[0]["items"]), 5)
        self.assertEqual(len(phon[2]["references"]), 8)
        self.assertEqual(pages[23]["sections"][0]["items"], [])
        self.assertEqual(pages[25]["sections"][1]["new_items"], ["موز"])
        self.assertEqual(unicodedata.normalize("NFC",
            pages[25]["sections"][1]["selective_visible_marks"]["عزم"]), "عَزْم")
        self.assertEqual([len(s["items"]) for s in pages[26]["sections"]], [8, 8])
        self.assertIn("بدر", pages[26]["sections"][1]["unresolved_lexical_identity"])
        self.assertNotIn("docs/TEXTBOOK_TOPIC1_EXERCISE_WITNESSES.json",
            Path("assets/data/corpus_manifest.json").read_text())
