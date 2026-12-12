"""Editorial advanced Arabic lexicon: quality and provenance safeguards."""
import json
import re
import unittest
from pathlib import Path
from validate_dictionary import ROOT, load_corpus

FILES = [
    "assets/data/entries_advanced_ecology_20261025_b.json",
    "assets/data/entries_advanced_institutions_20261025_b.json",
]

class EditorialSupplementTests(unittest.TestCase):
    def test_complete_original_cards_and_no_unsupported_book_references(self):
        for name in FILES:
            p = ROOT / name
            self.assertTrue(p.exists(), name)
            obj = json.loads(p.read_text(encoding="utf-8"))
            self.assertEqual(obj["source_status"], "independent_advanced_explanations_not_collated")
            cards = obj["entries"]
            self.assertGreaterEqual(len(cards), 25, name)
            ids = set()
            for e in cards:
                self.assertNotIn(e["id"], ids)
                ids.add(e["id"])
                if e["id"] == "editorial_earth_20261025_b_016":
                    ref, = e["book_references"]
                    self.assertEqual(ref["source_type"], "print_textbook_index_position")
                    self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["index"]), (2, 1, 3, 57))
                    self.assertEqual((ref["printed_glossary_position"], ref["pdf_glossary_page"],
                                      ref["printed_lesson_page"], ref["pdf_lesson_page"]), (15, 228, 55, 83))
                elif e["id"] == "editorial_institution_20261025_b_007":
                    ref, = e["book_references"]
                    self.assertEqual((ref["book"], ref["part"], ref["chapter"]), (2, 2, 11))
                    self.assertEqual((ref["printed_glossary_position"], ref["pdf_glossary_page"],
                                      ref["printed_lesson_page"], ref["pdf_lesson_page"]), (53, 228, 280, 74))
                    self.assertEqual(ref["printed_headword"], "مُحايِد")
                    self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/حيد", e["sources"])
                elif e["id"] == "editorial_earth_20261025_b_019":
                    ref, = e["book_references"]
                    self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["index"]), (4, 1, 4, 88))
                    self.assertEqual(ref["source_type"], "print_textbook_index_position")
                    self.assertEqual((ref["printed_headword"], ref["printed_glossary_position"],
                                      ref["printed_glossary_page"], ref["pdf_glossary_page"]),
                                     ("وَادٍ", 52, 200, 218))
                    self.assertNotIn("pdf_lesson_page", ref)
                    self.assertNotIn("printed_lesson_page", ref)
                elif e["id"] == "editorial_earth_20261025_b_024":
                    ref, = e["book_references"]
                    self.assertEqual((ref["book"], ref["part"], ref["chapter"], ref["printed_glossary_position"]), (4, 2, 16, 30))
                    self.assertEqual((ref["printed_glossary_page"], ref["pdf_glossary_page"],
                                      ref["printed_lesson_page"], ref["pdf_lesson_page"]), (435, 219, 399, 183))
                    self.assertIn("https://www.arabicacademy.gov.eg/ar/search_engine/roots/سدد", e["sources"])
                else:
                    self.assertEqual(e["book_references"], [])
                self.assertEqual(e["editorial_level_hint"], 4)
                self.assertGreater(len(e["meaning_ar"]), 20, e["arabic"])
                for key in ("grammar", "collocations", "examples_ar"):
                    self.assertTrue(e[key], f"{name}:{e['arabic']} {key}")
                self.assertIn("usage_note_ar", e)
                self.assertNotRegex(e["arabic"], r"[A-Za-zА-Яа-яЁё]")
                self.assertTrue(re.search(r"[\u064b-\u0652]", e["arabic"]), e["arabic"])
    def test_both_new_chunks_are_activated(self):
        loaded = load_corpus()
        for p in FILES:
            self.assertIn(p, loaded["files"])

if __name__ == "__main__":
    unittest.main()
